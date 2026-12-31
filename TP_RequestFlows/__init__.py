from TP_Requests.http import TP_HTTP_REQUEST
from TP_HTTP_Request_Response_Parser import TP_HTTP_REQUEST_PARSER, TP_HTTP_RESPONSE_PARSER
import json_duplicate_keys as jdks
from TP_Generator import Utils, MFA_Generator, Nonce_Generator, QR_Generator
from collections import OrderedDict
import os, datetime, re, time, yaml


AUTO_LOGIN = dict()

def run_flows(FlowRules, USER_PROFILES=None, add_object=dict(), update_object=dict(), delete_object=dict(), update_object_mode="replace", ReqTimeout=60, ReqDelaytime=0, sleeptime=20, separator="||", parse_index="$", dupSign_start="{{{", dupSign_end="}}}", ordered_dict=False, skipDuplicated=True, update_content_length=True, proxy_server=None, verbose=True):
	runflow_success = True
	Flows = dict()
	USER_INPUT = dict()
	CACHED_VARS = dict()

	
	if USER_PROFILES is None:
		USER_PROFILES = dict()
	elif type(USER_PROFILES) in [dict, OrderedDict]: pass
	elif isinstance(USER_PROFILES, (str, bytes)) and os.path.isfile(USER_PROFILES) and os.path.splitext(os.fsdecode(USER_PROFILES))[1].lower() in [".yaml", ".yml"]:
		with open(USER_PROFILES, "r", encoding="utf-8") as file:
			USER_PROFILES = yaml.safe_load(file)
			if USER_PROFILES is None:
				USER_PROFILES = dict()
	else:
		USER_PROFILES = dict()

	def kwvars(Flows, environments, USER_PROFILES=USER_PROFILES, USER_INPUT=USER_INPUT):
		vars = dict()

		for importLib in environments.get("libs", []):
			exec(importLib)

		for name, variable in environments.get("vars", {}).items():
			if name in CACHED_VARS:
				vars[name] = CACHED_VARS[name]
			else:
				if variable["runCode"]:
					try:
						if "LOOPVAR" in variable and "CONDITION" in variable:
							for LOOPDATA in eval(variable["LOOPVAR"]):
								if eval(variable["CONDITION"]):
									CACHED_VARS[name] = vars[name] = eval(variable["value"])
									break
						else:
							CACHED_VARS[name] = vars[name] = eval(variable["value"])

					except Exception:
						pass
				else:
					CACHED_VARS[name] = vars[name] = variable["value"]

		return vars

	def get_newData(ori_Data, new_Data):
		try:
			ori_DataType = type(ori_Data)
			new_DataType = type(eval(new_Data))

			if ori_DataType == new_DataType or (ori_DataType in [int, float] and new_DataType in [int, float]) or new_DataType == bytes:
				return eval(new_Data)
		except Exception as e:
			pass

		return new_Data

	def ts():
		return datetime.datetime.now().strftime(f"[\x1b[34m%Y-%m-%d %H:%M:%S\x1b[0m]")


	if type(FlowRules) == jdks.JSON_DUPLICATE_KEYS: pass
	elif type(FlowRules) in [dict, OrderedDict]:
		FlowRules = jdks.JSON_DUPLICATE_KEYS(FlowRules)
	elif isinstance(FlowRules, (str, bytes)) and os.path.isfile(FlowRules) and os.path.splitext(os.fsdecode(FlowRules))[1].lower() in [".yaml", ".yml"]:
		with open(FlowRules, "r", encoding="utf-8") as file:
			FlowRules = jdks.JSON_DUPLICATE_KEYS(yaml.safe_load(file))
	else:
		exit("\x1b[31m[-] Invalid Flow Rules\x1b[0m")

	if update_object_mode not in ["replace", "append", "prepend"]:
		update_object_mode = "replace"


	total_rawReq = len(FlowRules.get("RequestFlow")["value"])
	i = 0
	while i < total_rawReq:
		reqNum = str(i+1)

		AttemptAutoLogin = Flows.get(reqNum, {}).get("AttemptAutoLogin", 0)

		request_config = FlowRules.get("ConfigFlow")["value"][reqNum]
		Coding = request_config.get("Coding", "utf-8")

		with open(FlowRules.get("RequestFlow")["value"][reqNum], encoding=Coding) as request_file:
			rawRequest = request_file.read()

		req = TP_HTTP_REQUEST(rawRequest, Coding, separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end, ordered_dict=ordered_dict, skipDuplicated=skipDuplicated)

		# Wait for user input if required
		WaitForUserInput = request_config.get("WaitForUserInput", False)
		if type(WaitForUserInput) == list:
			for WaitForUserInput_item in WaitForUserInput:
				if WaitForUserInput_item.get("enabled", False):
					if WaitForUserInput_item.get("variableName", False):
						USER_INPUT[WaitForUserInput_item.get("variableName")] = input(WaitForUserInput_item.get("message"))
					else:
						input(WaitForUserInput_item.get("message"))

		resolved_vars = kwvars(Flows, FlowRules.get("environments")["value"])

		# Update request path parameters based on the configuration
		if "PathParams" in request_config:
			PathParams = request_config["PathParams"]
			if type(PathParams) in [dict, OrderedDict]:
				for name in PathParams:
					try:
						value = PathParams[name]["value"]
						ori_value = value
						for autologin_key in re.findall("\\{AUTO_LOGIN\\|\\|(.+?)\\}", value):
							if autologin_key in AUTO_LOGIN:
								value = value.replace("{AUTO_LOGIN||"+autologin_key+"}", str(AUTO_LOGIN[autologin_key]))

						if re.match("\\{AUTO_LOGIN\\|\\|(.+?)\\}", value): continue

						value = value.format(**resolved_vars)
						if "JSON_DUPLICATE_KEYS_ERROR" in value:
							for k in list(set(re.findall("\\{(.+?)\\}", ori_value))):
								if CACHED_VARS[k] == "JSON_DUPLICATE_KEYS_ERROR":
									if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format("{"+k+"}"))

							runflow_success = False
							break

						req.RequestParser.request_paths.update(name, get_newData(req.RequestParser.request_paths.get(name, separator=separator, parse_index=parse_index)["value"], value), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)

					except KeyError as e:
						if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format("{"+str(e)[1:-1]+"}"))

						runflow_success = False
						break

					except Exception as e:
						pass

		# Update request query parameters based on the configuration
		if "QueryParams" in request_config:
			QueryParams = request_config["QueryParams"]
			if type(QueryParams) in [dict, OrderedDict]:
				for name in QueryParams:
					try:
						value = QueryParams[name]["value"]
						ori_value = value
						for autologin_key in re.findall("\\{AUTO_LOGIN\\|\\|(.+?)\\}", value):
							if autologin_key in AUTO_LOGIN:
								value = value.replace("{AUTO_LOGIN||"+autologin_key+"}", str(AUTO_LOGIN[autologin_key]))

						if re.match("\\{AUTO_LOGIN\\|\\|(.+?)\\}", value): continue

						value = value.format(**resolved_vars)
						if "JSON_DUPLICATE_KEYS_ERROR" in value:
							for k in list(set(re.findall("\\{(.+?)\\}", ori_value))):
								if CACHED_VARS[k] == "JSON_DUPLICATE_KEYS_ERROR":
									if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format("{"+k+"}"))

							runflow_success = False
							break

						req.RequestParser.request_queryParams.update(name.format(**resolved_vars), get_newData(req.RequestParser.request_queryParams.get(name, separator=separator, parse_index=parse_index)["value"], value), allow_new_key=QueryParams[name]["addNew"], separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)

					except KeyError as e:
						if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format("{"+str(e)[1:-1]+"}"))

						runflow_success = False
						break

					except Exception as e:
						pass

		# Update request headers based on the configuration
		if "HTTPHeaders" in request_config:
			HTTPHeaders = request_config["HTTPHeaders"]
			if type(HTTPHeaders) in [dict, OrderedDict]:
				for name in HTTPHeaders:
					try:
						value = HTTPHeaders[name]["value"]
						ori_value = value
						for autologin_key in re.findall("\\{AUTO_LOGIN\\|\\|(.+?)\\}", value):
							if autologin_key in AUTO_LOGIN:
								value = value.replace("{AUTO_LOGIN||"+autologin_key+"}", str(AUTO_LOGIN[autologin_key]))

						if re.match("\\{AUTO_LOGIN\\|\\|(.+?)\\}", value): continue

						value = value.format(**resolved_vars)
						if "JSON_DUPLICATE_KEYS_ERROR" in value:
							for k in list(set(re.findall("\\{(.+?)\\}", ori_value))):
								if CACHED_VARS[k] == "JSON_DUPLICATE_KEYS_ERROR":
									if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format("{"+k+"}"))

							runflow_success = False
							break

						req.RequestParser.request_headers.update(name.format(**resolved_vars), get_newData(req.RequestParser.request_headers.get(name, separator=separator, parse_index=parse_index)["value"], value), allow_new_key=HTTPHeaders[name]["addNew"], separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)

					except KeyError as e:
						if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format("{"+str(e)[1:-1]+"}"))

						runflow_success = False
						break

					except Exception as e:
						pass

		# Update request cookies based on the configuration
		if "HTTPCookies" in request_config:
			HTTPCookies = request_config["HTTPCookies"]
			if type(HTTPCookies) in [dict, OrderedDict]:
				for name in HTTPCookies:
					try:
						value = HTTPCookies[name]["value"]
						ori_value = value
						for autologin_key in re.findall("\\{AUTO_LOGIN\\|\\|(.+?)\\}", value):
							if autologin_key in AUTO_LOGIN:
								value = value.replace("{AUTO_LOGIN||"+autologin_key+"}", str(AUTO_LOGIN[autologin_key]))

						if re.match("\\{AUTO_LOGIN\\|\\|(.+?)\\}", value): continue

						value = value.format(**resolved_vars)
						if "JSON_DUPLICATE_KEYS_ERROR" in value:
							for k in list(set(re.findall("\\{(.+?)\\}", ori_value))):
								if CACHED_VARS[k] == "JSON_DUPLICATE_KEYS_ERROR":
									if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format("{"+k+"}"))

							runflow_success = False
							break

						req.RequestParser.request_cookies.update(name.format(**resolved_vars), get_newData(req.RequestParser.request_cookies.get(name, separator=separator, parse_index=parse_index)["value"], value), allow_new_key=HTTPCookies[name]["addNew"], separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)

					except KeyError as e:
						if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format("{"+str(e)[1:-1]+"}"))

						runflow_success = False
						break

					except Exception as e:
						pass

		# Update request body based on the configuration
		if "RequestBody" in request_config:
			RequestBody = request_config["RequestBody"]
			if type(RequestBody) in [dict, OrderedDict]:
				for name in RequestBody:
					try:
						value = RequestBody[name]["value"]
						ori_value = value
						for autologin_key in re.findall("\\{AUTO_LOGIN\\|\\|(.+?)\\}", value):
							if autologin_key in AUTO_LOGIN:
								value = value.replace("{AUTO_LOGIN||"+autologin_key+"}", str(AUTO_LOGIN[autologin_key]))

						if re.match("\\{AUTO_LOGIN\\|\\|(.+?)\\}", value): continue

						value = value.format(**resolved_vars)
						if "JSON_DUPLICATE_KEYS_ERROR" in value:
							for k in list(set(re.findall("\\{(.+?)\\}", ori_value))):
								if CACHED_VARS[k] == "JSON_DUPLICATE_KEYS_ERROR":
									if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format("{"+k+"}"))

							runflow_success = False
							break

						req.RequestParser.request_body.update("data"+separator+name.format(**resolved_vars), get_newData(req.RequestParser.request_body.get("data"+separator+name, separator=separator, parse_index=parse_index)["value"], value), allow_new_key=RequestBody[name]["addNew"], separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)

					except KeyError as e:
						if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format("{"+str(e)[1:-1]+"}"))

						runflow_success = False
						break

					except Exception as e:
						pass
			else:
				try:
					if type(RequestBody) == bytes:
						value = req.RequestParser.bytes_to_string(RequestBody)
					else:
						value = str(RequestBody)
					ori_value = value

					for autologin_key in re.findall("\\{AUTO_LOGIN\\|\\|(.+?)\\}", value):
						if autologin_key in AUTO_LOGIN:
							value = value.replace("{AUTO_LOGIN||"+autologin_key+"}", str(AUTO_LOGIN[autologin_key]))
						else:
							value = value.replace("{AUTO_LOGIN||"+autologin_key+"}", "[AUTOLOGIN||"+autologin_key+" UNDEFINED]")

					value = value.format(**resolved_vars)
					if "JSON_DUPLICATE_KEYS_ERROR" in value:
						for k in list(set(re.findall("\\{(.+?)\\}", ori_value))):
							if CACHED_VARS[k] == "JSON_DUPLICATE_KEYS_ERROR":
								if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format("{"+k+"}"))

						runflow_success = False

					req.RequestParser.request_body.update("data", value)
					req.RequestParser.request_body.update("dataType", "unknown")

				except KeyError as e:
						if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format("{"+str(e)[1:-1]+"}"))

						runflow_success = False

				except Exception as e:
					pass

		if not runflow_success:
			runflow_result = { "flow": False, "success": False, "data": Flows }
			break


		if type(add_object) in [dict, OrderedDict] and reqNum in add_object:
			for obj in add_object[reqNum]:
				if obj == "QueryParams" and type(add_object[reqNum]["QueryParams"]) in [dict, OrderedDict]:
					for name, value in add_object[reqNum]["QueryParams"].items():
						req.RequestParser.request_queryParams.set(name, value, separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)

				if obj == "HTTPHeaders" and type(add_object[reqNum]["HTTPHeaders"]) in [dict, OrderedDict]:
					for name, value in add_object[reqNum]["HTTPHeaders"].items():
						req.RequestParser.request_headers.set(name, value, separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)

				if obj == "HTTPCookies" and type(add_object[reqNum]["HTTPCookies"]) in [dict, OrderedDict]:
					for name, value in add_object[reqNum]["HTTPCookies"].items():
						req.RequestParser.request_cookies.set(name, value, separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)

				if obj == "RequestBody" and type(add_object[reqNum]["RequestBody"]) in [dict, OrderedDict]:
					for name, value in add_object[reqNum]["RequestBody"].items():
						req.RequestParser.request_body.set("data"+separator+name, value, separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)


		if type(update_object) in [dict, OrderedDict] and reqNum in update_object:
			for obj in update_object[reqNum]:
				if obj == "RequestMethod":
					if update_object_mode == "append":
						req.RequestParser.request_method = "{}{}".format(req.RequestParser.request_method, update_object[reqNum]["RequestMethod"])
					elif update_object_mode == "prepend":
						req.RequestParser.request_method = "{}{}".format(update_object[reqNum]["RequestMethod"], req.RequestParser.request_method)
					else:
						req.RequestParser.request_method = update_object[reqNum]["RequestMethod"]

				if obj == "PathParams" and type(update_object[reqNum]["PathParams"]) in [dict, OrderedDict]:
					for name, value in update_object[reqNum]["PathParams"].items():
						if update_object_mode == "append":
							req.RequestParser.request_paths.update(name, get_newData(req.RequestParser.request_paths.get(name, separator=separator, parse_index=parse_index)["value"], "{}{}".format(req.RequestParser.request_paths.get(name, separator=separator, parse_index=parse_index)["value"], value)), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)
						elif update_object_mode == "prepend":
							req.RequestParser.request_paths.update(name, get_newData(req.RequestParser.request_paths.get(name, separator=separator, parse_index=parse_index)["value"], "{}{}".format(value, req.RequestParser.request_paths.get(name, separator=separator, parse_index=parse_index)["value"])), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)
						else:
							req.RequestParser.request_paths.update(name, get_newData(req.RequestParser.request_paths.get(name, separator=separator, parse_index=parse_index)["value"], value), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)

				if obj == "QueryParams" and type(update_object[reqNum]["QueryParams"]) in [dict, OrderedDict]:
					for name, value in update_object[reqNum]["QueryParams"].items():
						if update_object_mode == "append":
							req.RequestParser.request_queryParams.update(name, get_newData(req.RequestParser.request_queryParams.get(name, separator=separator, parse_index=parse_index)["value"], "{}{}".format(req.RequestParser.request_queryParams.get(name, separator=separator, parse_index=parse_index)["value"], value)), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)
						elif update_object_mode == "prepend":
							req.RequestParser.request_queryParams.update(name, get_newData(req.RequestParser.request_queryParams.get(name, separator=separator, parse_index=parse_index)["value"], "{}{}".format(value, req.RequestParser.request_queryParams.get(name, separator=separator, parse_index=parse_index)["value"])), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)
						else:
							req.RequestParser.request_queryParams.update(name, get_newData(req.RequestParser.request_queryParams.get(name, separator=separator, parse_index=parse_index)["value"], value), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)

				if obj == "RequestFragment":
					if update_object_mode == "append":
						req.RequestParser.request_fragment = "{}{}".format(req.RequestParser.request_fragment, update_object[reqNum]["RequestFragment"])
					elif update_object_mode == "prepend":
						req.RequestParser.request_fragment = "{}{}".format(update_object[reqNum]["RequestFragment"], req.RequestParser.request_fragment)
					else:
						req.RequestParser.request_fragment = update_object[reqNum]["RequestFragment"]

				if obj == "HTTPVersion":
					if update_object_mode == "append":
						req.RequestParser.request_httpVersion = "{}{}".format(req.RequestParser.request_httpVersion, update_object[reqNum]["HTTPVersion"])
					elif update_object_mode == "prepend":
						req.RequestParser.request_httpVersion = "{}{}".format(update_object[reqNum]["HTTPVersion"], req.RequestParser.request_httpVersion)
					else:
						req.RequestParser.request_httpVersion = update_object[reqNum]["HTTPVersion"]

				if obj == "HTTPHeaders" and type(update_object[reqNum]["HTTPHeaders"]) in [dict, OrderedDict]:
					for name, value in update_object[reqNum]["HTTPHeaders"].items():
						if update_object_mode == "append":
							req.RequestParser.request_headers.update(name, get_newData(req.RequestParser.request_headers.get(name, separator=separator, parse_index=parse_index)["value"], "{}{}".format(req.RequestParser.request_headers.get(name, separator=separator, parse_index=parse_index)["value"], value)), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)
						elif update_object_mode == "prepend":
							req.RequestParser.request_headers.update(name, get_newData(req.RequestParser.request_headers.get(name, separator=separator, parse_index=parse_index)["value"], "{}{}".format(value, req.RequestParser.request_headers.get(name, separator=separator, parse_index=parse_index)["value"])), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)
						else:
							req.RequestParser.request_headers.update(name, get_newData(req.RequestParser.request_headers.get(name, separator=separator, parse_index=parse_index)["value"], value), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)

				if obj == "HTTPCookies" and type(update_object[reqNum]["HTTPCookies"]) in [dict, OrderedDict]:
					for name, value in update_object[reqNum]["HTTPCookies"].items():
						if update_object_mode == "append":
							req.RequestParser.request_cookies.update(name, get_newData(req.RequestParser.request_cookies.get(name, separator=separator, parse_index=parse_index)["value"], "{}{}".format(req.RequestParser.request_cookies.get(name, separator=separator, parse_index=parse_index)["value"], value)), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)
						elif update_object_mode == "prepend":
							req.RequestParser.request_cookies.update(name, get_newData(req.RequestParser.request_cookies.get(name, separator=separator, parse_index=parse_index)["value"], "{}{}".format(value, req.RequestParser.request_cookies.get(name, separator=separator, parse_index=parse_index)["value"])), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)
						else:
							req.RequestParser.request_cookies.update(name, get_newData(req.RequestParser.request_cookies.get(name, separator=separator, parse_index=parse_index)["value"], value), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)

				if obj == "RequestBody":
					if type(update_object[reqNum]["RequestBody"]) in [dict, OrderedDict]:
						for name, value in update_object[reqNum]["RequestBody"].items():
							if update_object_mode == "append":
								req.RequestParser.request_body.update("data"+separator+name, get_newData(req.RequestParser.request_body.get("data"+separator+name, separator=separator, parse_index=parse_index)["value"], "{}{}".format(req.RequestParser.request_body.get("data"+separator+name, separator=separator, parse_index=parse_index)["value"], value)), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)
							elif update_object_mode == "prepend":
								req.RequestParser.request_body.update("data"+separator+name, get_newData(req.RequestParser.request_body.get("data"+separator+name, separator=separator, parse_index=parse_index)["value"], "{}{}".format(value, req.RequestParser.request_body.get("data"+separator+name, separator=separator, parse_index=parse_index)["value"])), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)
							else:
								req.RequestParser.request_body.update("data"+separator+name, get_newData(req.RequestParser.request_body.get("data"+separator+name, separator=separator, parse_index=parse_index)["value"], value), separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end)
					else:
						if update_object_mode == "append":
							req.RequestParser.request_body.update("data", get_newData(req.RequestParser.request_body.get("data")["value"], "{}{}".format(req.RequestParser.request_body.get("data")["value"], update_object[reqNum]["RequestBody"])))
						elif update_object_mode == "prepend":
							req.RequestParser.request_body.update("data", get_newData(req.RequestParser.request_body.get("data")["value"], "{}{}".format(update_object[reqNum]["RequestBody"], req.RequestParser.request_body.get("data")["value"])))
						else:
							req.RequestParser.request_body.update("data", update_object[reqNum]["RequestBody"])

						req.RequestParser.request_body.update("dataType", "unknown")


		if type(delete_object) in [dict, OrderedDict] and reqNum in delete_object:
			for obj in delete_object[reqNum]:
				if obj == "QueryParams" and type(delete_object[reqNum]["QueryParams"]) == list:
					for name in delete_object[reqNum]["QueryParams"]:
						req.RequestParser.request_queryParams.delete(name, separator=separator, parse_index=parse_index)

				if obj == "HTTPHeaders" and type(delete_object[reqNum]["HTTPHeaders"]) == list:
					for name in delete_object[reqNum]["HTTPHeaders"]:
						req.RequestParser.request_headers.delete(name, separator=separator, parse_index=parse_index)

				if obj == "HTTPCookies" and type(delete_object[reqNum]["HTTPCookies"]) == list:
					for name in delete_object[reqNum]["HTTPCookies"]:
						req.RequestParser.request_cookies.delete(name, separator=separator, parse_index=parse_index)

				if obj == "RequestBody" and type(delete_object[reqNum]["RequestBody"]) == list:
					for name in delete_object[reqNum]["RequestBody"]:
						req.RequestParser.request_body.delete("data"+separator+name, separator=separator, parse_index=parse_index)


		Scheme = request_config["Scheme"]
		Host = request_config["Host"]
		Port = request_config["Port"]
		Flows[reqNum] = req.sendRequest(Host, Port, Scheme, ReqTimeout=ReqTimeout, update_content_length=update_content_length, proxy_server=proxy_server)
		Flows[reqNum]["AttemptAutoLogin"] = AttemptAutoLogin

		# Refresh run-code variables that depend on this request after an auto-login retry replaces the previous response
		if AttemptAutoLogin == 1:
			for name, variable in FlowRules.get("environments")["value"]["vars"].items():
				if variable["runCode"] and name in CACHED_VARS:
					value = variable["value"]
					if "Flows['{}']".format(reqNum) in value or 'Flows["{}"]'.format(reqNum) in value:
						CACHED_VARS.pop(name, None)

		if verbose:
			ResponseParser = TP_HTTP_RESPONSE_PARSER(Flows[reqNum]["rawResponse"], separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end, ordered_dict=ordered_dict, skipDuplicated=skipDuplicated)

			if req.RequestParser.request_method.upper() == "GET":
				RequestMethod = "\x1b[30;42m {} \x1b[0m".format(req.RequestParser.request_method)
			elif req.RequestParser.request_method.upper() == "POST":
				RequestMethod = "\x1b[30;46m {} \x1b[0m".format(req.RequestParser.request_method)
			elif req.RequestParser.request_method.upper() == "PUT":
				RequestMethod = "\x1b[30;43m {} \x1b[0m".format(req.RequestParser.request_method)
			elif req.RequestParser.request_method.upper() == "DELETE":
				RequestMethod = "\x1b[30;41m {} \x1b[0m".format(req.RequestParser.request_method)
			elif req.RequestParser.request_method.upper() == "PATCH":
				RequestMethod = "\x1b[30;45m {} \x1b[0m".format(req.RequestParser.request_method)
			elif req.RequestParser.request_method.upper() == "OPTIONS":
				RequestMethod = "\x1b[30;44m {} \x1b[0m".format(req.RequestParser.request_method)
			elif req.RequestParser.request_method.upper() == "HEAD":
				RequestMethod = "\x1b[30;47m {} \x1b[0m".format(req.RequestParser.request_method)
			else:
				RequestMethod = "\x1b[30;107m {} \x1b[0m".format(req.RequestParser.request_method)

			if type(ResponseParser.response_statusCode) == int:
				if 100 <= ResponseParser.response_statusCode < 200:
					Response_Status = "| \x1b[34m{} {} \x1b[0m".format(ResponseParser.response_statusCode, ResponseParser.response_statusText)
				elif 200 <= ResponseParser.response_statusCode < 300:
					Response_Status = "| \x1b[32m{} {} \x1b[0m".format(ResponseParser.response_statusCode, ResponseParser.response_statusText)
				elif 300 <= ResponseParser.response_statusCode < 400:
					Response_Status = "| \x1b[36m{} {} \x1b[0m".format(ResponseParser.response_statusCode, ResponseParser.response_statusText)
				elif 400 <= ResponseParser.response_statusCode < 500:
					Response_Status = "| \x1b[33m{} {} \x1b[0m".format(ResponseParser.response_statusCode, ResponseParser.response_statusText)
				elif 500 <= ResponseParser.response_statusCode < 600:
					Response_Status = "| \x1b[31m{} {} \x1b[0m".format(ResponseParser.response_statusCode, ResponseParser.response_statusText)
				else:
					Response_Status = "| \x1b[37m{} {} \x1b[0m".format(ResponseParser.response_statusCode, ResponseParser.response_statusText)
			else:
				Response_Status = "| \x1b[37m{} {} \x1b[0m".format(ResponseParser.response_statusCode, ResponseParser.response_statusText)

			RequestTime = "| RT: {}ms".format(Flows[reqNum]['RequestTime'])
			if Flows[reqNum]['RequestTime'] >= sleeptime * 1000 or Flows[reqNum]['RequestTime'] < 0: RequestTime = "| \x1b[1;31mRT: {}ms\x1b[0m".format(Flows[reqNum]['RequestTime'])

			print(f"{ts()} " +
				RequestMethod + " " +
				f"\x1b[32m{f'{Scheme}://{Host}' if (Scheme=='https' and Port==443) or (Scheme=='http' and Port==80) else f'{Scheme}://{Host}:{Port}'}" +
				re.split("\r\n|\n", re.split("\r\n\r\n|\n\n", Flows[reqNum]["rawRequest"], 1)[0])[0].split(" ")[1] + "\x1b[0m " +
				Response_Status +
				f"| CL: {ResponseParser.response_headers.get('Content-Length', case_insensitive=True)['value']} " +
				RequestTime
			)

		# AUTO LOGIN
		if FlowRules.get("AutoLogin||Matcher")["value"] != "JSON_DUPLICATE_KEYS_ERROR":
			flag_AutoLogin = False
			CONDITION = FlowRules.get("AutoLogin||Matcher||CONDITION")["value"]
			if CONDITION == "OR":
				flag_AutoLogin = False
				for pattern in FlowRules.get("AutoLogin||Matcher||PATTERN")["value"]:
					if type(Flows[reqNum]["rawResponse"]) == bytes:
						pattern = pattern.encode()

					if re.search(pattern, Flows[reqNum]["rawResponse"]):
						flag_AutoLogin = True
						break
			elif CONDITION == "AND":
				flag_AutoLogin = True
				for pattern in FlowRules.get("AutoLogin||Matcher||PATTERN")["value"]:
					if type(Flows[reqNum]["rawResponse"]) == bytes:
						pattern = pattern.encode()

					if not re.search(pattern, Flows[reqNum]["rawResponse"]):
						flag_AutoLogin = False
						break

			if flag_AutoLogin:
				# Check if the maximum number of auto-login attempts has been reached
				if AttemptAutoLogin != 0:
					if verbose: print("\x1b[1;31m[-] AutoLogin failed, please check the AutoLogin flow rules and try again.\x1b[0m")

					runflow_result = { "flow": (reqNum == str(total_rawReq)), "success": False, "data": Flows }
					runflow_success = False
					break

				Flows[reqNum]["AttemptAutoLogin"] += 1

				AutoLogin_FlowRules = FlowRules.get("AutoLogin||ObtainSessionToken_FlowRules")["value"]
				if type(AutoLogin_FlowRules) == str: AutoLogin_FlowRules = AutoLogin_FlowRules.format(**CACHED_VARS)

				run_result = run_flows(AutoLogin_FlowRules, USER_PROFILES, ReqTimeout=ReqTimeout, ReqDelaytime=ReqDelaytime, sleeptime=sleeptime, separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end, ordered_dict=ordered_dict, skipDuplicated=skipDuplicated, update_content_length=update_content_length, proxy_server=proxy_server)
				if run_result["flow"] and run_result["success"]:
					Flows_AutoLogin = run_result["data"]
					for k,v in FlowRules.get("AutoLogin||Extractors")["value"].items():
						AUTO_LOGIN[k] = eval(v)
					i -= 1
					reqNum = str(i+1)
				else:
					if verbose: print("\x1b[1;31m[-] AutoLogin failed, please check the AutoLogin flow rules and try again.\x1b[0m")

					runflow_result = { "flow": (reqNum == str(total_rawReq)), "success": False, "data": Flows }
					runflow_success = False
					break

		# Implement request delay based on the configuration
		DelayTime = request_config.get("DelayTime")
		if isinstance(DelayTime, (int, float)):
			if DelayTime > 0:
				time.sleep(DelayTime)
		elif ReqDelaytime > 0:
			time.sleep(ReqDelaytime)

		# Check if the request flow has been completed successfully
		if reqNum == str(total_rawReq):
			kwvars(Flows, FlowRules.get("environments")["value"])

			if FlowRules.get("PATTERN_SuccessFlow")["value"] != "JSON_DUPLICATE_KEYS_ERROR" and type(FlowRules.get("PATTERN_SuccessFlow")["value"]) == str:
				PATTERN_SuccessFlow = FlowRules.get("PATTERN_SuccessFlow")["value"]
				if type(Flows[reqNum]["rawResponse"]) == bytes:
					PATTERN_SuccessFlow = PATTERN_SuccessFlow.encode()

				if not re.search(PATTERN_SuccessFlow, Flows[reqNum]["rawResponse"]):
					if verbose: print("\x1b[1;31m[-] THE REQUEST FLOW HAS NOT BEEN COMPLETED SUCCESSFULLY. PLEASE CHECK AGAIN.\x1b[0m")

					runflow_result = { "flow": True, "success": False, "data": Flows }
					runflow_success = False
					break

				if verbose: print("\x1b[1;34m[+] THE REQUEST FLOW HAS BEEN COMPLETED SUCCESSFULLY.\x1b[0m")

		i += 1


	# Format and print the additional output if it exists
	AdditionalOutput = FlowRules.get("AdditionalOutput")["value"]
	if isinstance(AdditionalOutput, list) and all(isinstance(item, str) for item in AdditionalOutput):
		# Define a custom dictionary class that returns "N/A" for missing keys
		class MissingFormatValue(str):
			def __format__(self, format_spec):
				try:
					return super().__format__(format_spec)
				except ValueError:
					return "N/A"

		class DefaultFormatDict(dict):
			def __missing__(self, key):
				return MissingFormatValue("N/A")

		AdditionalOutput = "\n".join(AdditionalOutput)
		print(AdditionalOutput.format_map(DefaultFormatDict(CACHED_VARS)))


	# Return the result of the flow execution
	if not runflow_success:
		return runflow_result
	return { "flow": True, "success": True, "data": Flows }