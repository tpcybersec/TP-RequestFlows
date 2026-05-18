from TP_Requests.http import TP_HTTP_REQUEST
from TP_HTTP_Request_Response_Parser import TP_HTTP_REQUEST_PARSER, TP_HTTP_RESPONSE_PARSER
import json_duplicate_keys as jdks
from TP_Generator import Utils, MFA_Generator, Nonce_Generator, QR_Generator
from collections import OrderedDict
import os, datetime, re, time


AUTO_LOGIN = dict()

def run_flows(FlowRules, add_object=dict(), update_object=dict(), delete_object=dict(), update_object_mode="replace", ReqTimeout=60, ReqDelaytime=0, sleeptime=20, separator="||", parse_index="$", dupSign_start="{{{", dupSign_end="}}}", ordered_dict=False, skipDuplicated=True, update_content_length=True, proxy_server=None, verbose=True):
	def kwvars(Flows, environments):
		vars = dict()

		for importLib in environments["libs"]: exec(importLib)

		for name in environments["vars"]:
			if environments["vars"][name]["runCode"]:
				try:
					vars[name] = "JSON_DUPLICATE_KEYS_ERROR"
					if "LOOPVAR" in environments["vars"][name] and "CONDITION" in environments["vars"][name]:
						for LOOPDATA in eval(environments["vars"][name]["LOOPVAR"]):
							if eval(environments["vars"][name]["CONDITION"]):
								vars[name] = eval(environments["vars"][name]["value"])
								break
					else:
						vars[name] = eval(environments["vars"][name]["value"])
				except Exception as e:
					pass
			else:
				vars[name] = environments["vars"][name]["value"]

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


	Flows = dict()

	if type(FlowRules) == jdks.JSON_DUPLICATE_KEYS: pass
	elif type(FlowRules) in [dict, OrderedDict]:
		FlowRules = jdks.JSON_DUPLICATE_KEYS(FlowRules)
	elif os.path.isfile(FlowRules):
		FlowRules = jdks.load(FlowRules, _isDebug_=True)
	else:
		exit("\x1b[31m[-] Invalid Flow Rules\x1b[0m")

	if update_object_mode not in ["replace", "append", "prepend"]:
		update_object_mode = "replace"


	total_rawReq = len(FlowRules.get("RequestFlow")["value"])
	i = 0
	while i < total_rawReq:
		reqNum = str(i+1)

		Coding = "utf-8"
		try:
			Coding = FlowRules.get("ConfigFlow")["value"][reqNum]["Coding"]
		except Exception as e:
			pass

		rawRequest = open(FlowRules.get("RequestFlow")["value"][reqNum], encoding=Coding).read()

		req = TP_HTTP_REQUEST(rawRequest, Coding, separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end, ordered_dict=ordered_dict, skipDuplicated=skipDuplicated)

		if "PathParams" in FlowRules.get("ConfigFlow"+separator+reqNum)["value"]:
			PathParams = FlowRules.get("ConfigFlow"+separator+reqNum+separator+"PathParams")["value"]
			if type(PathParams) in [dict, OrderedDict]:
				for name in PathParams:
					try:
						value = PathParams[name]["value"]
						for autologin_key in re.findall("\\{AUTO_LOGIN\\|\\|(.+)\\}", value):
							if autologin_key in AUTO_LOGIN:
								value = value.replace("{AUTO_LOGIN||"+autologin_key+"}", str(AUTO_LOGIN[autologin_key]))

						value = value.format(**kwvars(Flows, FlowRules.get("environments")["value"]))
						if "JSON_DUPLICATE_KEYS_ERROR" in value:
							if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format(PathParams[name]["value"]))
							return {
								"flow": False,
								"success": False,
								"data": Flows
							}

						req.RequestParser.request_paths.update(name, get_newData(req.RequestParser.request_paths.get(name)["value"], value))
					except Exception as e:
						pass

		if "QueryParams" in FlowRules.get("ConfigFlow"+separator+reqNum)["value"]:
			QueryParams = FlowRules.get("ConfigFlow"+separator+reqNum+separator+"QueryParams")["value"]
			if type(QueryParams) in [dict, OrderedDict]:
				for name in QueryParams:
					try:
						value = QueryParams[name]["value"]
						for autologin_key in re.findall("\\{AUTO_LOGIN\\|\\|(.+)\\}", value):
							if autologin_key in AUTO_LOGIN:
								value = value.replace("{AUTO_LOGIN||"+autologin_key+"}", str(AUTO_LOGIN[autologin_key]))

						value = value.format(**kwvars(Flows, FlowRules.get("environments")["value"]))
						if "JSON_DUPLICATE_KEYS_ERROR" in value:
							if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format(QueryParams[name]["value"]))
							return {
								"flow": False,
								"success": False,
								"data": Flows
							}

						req.RequestParser.request_queryParams.update(name.format(**kwvars(Flows, FlowRules.get("environments")["value"])), get_newData(req.RequestParser.request_queryParams.get(name)["value"], value), allow_new_key=QueryParams[name]["addNew"])
					except Exception as e:
						pass

		if "HTTPHeaders" in FlowRules.get("ConfigFlow"+separator+reqNum)["value"]:
			HTTPHeaders = FlowRules.get("ConfigFlow"+separator+reqNum+separator+"HTTPHeaders")["value"]
			if type(HTTPHeaders) in [dict, OrderedDict]:
				for name in HTTPHeaders:
					try:
						value = HTTPHeaders[name]["value"]
						for autologin_key in re.findall("\\{AUTO_LOGIN\\|\\|(.+)\\}", value):
							if autologin_key in AUTO_LOGIN:
								value = value.replace("{AUTO_LOGIN||"+autologin_key+"}", str(AUTO_LOGIN[autologin_key]))

						value =  value.format(**kwvars(Flows, FlowRules.get("environments")["value"]))
						if "JSON_DUPLICATE_KEYS_ERROR" in value:
							if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format(HTTPHeaders[name]["value"]))
							return {
								"flow": False,
								"success": False,
								"data": Flows
							}

						req.RequestParser.request_headers.update(name.format(**kwvars(Flows, FlowRules.get("environments")["value"])), get_newData(req.RequestParser.request_headers.get(name)["value"], value), allow_new_key=HTTPHeaders[name]["addNew"])
					except Exception as e:
						pass

		if "HTTPCookies" in FlowRules.get("ConfigFlow"+separator+reqNum)["value"]:
			HTTPCookies = FlowRules.get("ConfigFlow"+separator+reqNum+separator+"HTTPCookies")["value"]
			if type(HTTPCookies) in [dict, OrderedDict]:
				for name in HTTPCookies:
					try:
						value = HTTPCookies[name]["value"]
						for autologin_key in re.findall("\\{AUTO_LOGIN\\|\\|(.+)\\}", value):
							if autologin_key in AUTO_LOGIN:
								value = value.replace("{AUTO_LOGIN||"+autologin_key+"}", str(AUTO_LOGIN[autologin_key]))

						value =  value.format(**kwvars(Flows, FlowRules.get("environments")["value"]))
						if "JSON_DUPLICATE_KEYS_ERROR" in value:
							if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format(HTTPCookies[name]["value"]))
							return {
								"flow": False,
								"success": False,
								"data": Flows
							}

						req.RequestParser.request_cookies.update(name.format(**kwvars(Flows, FlowRules.get("environments")["value"])), get_newData(req.RequestParser.request_cookies.get(name)["value"], value), allow_new_key=HTTPCookies[name]["addNew"])
					except Exception as e:
						pass

		if "RequestBody" in FlowRules.get("ConfigFlow"+separator+reqNum)["value"]:
			RequestBody = FlowRules.get("ConfigFlow"+separator+reqNum+separator+"RequestBody")["value"]
			if type(RequestBody) in [dict, OrderedDict]:
				for name in RequestBody:
					try:
						value = RequestBody[name]["value"]
						for autologin_key in re.findall("\\{AUTO_LOGIN\\|\\|(.+)\\}", value):
							if autologin_key in AUTO_LOGIN:
								value = value.replace("{AUTO_LOGIN||"+autologin_key+"}", str(AUTO_LOGIN[autologin_key]))

						value =  value.format(**kwvars(Flows, FlowRules.get("environments")["value"]))
						if "JSON_DUPLICATE_KEYS_ERROR" in value:
							if verbose: print("\x1b[31m[-] Could not get the {} value for next request\x1b[0m".format(RequestBody[name]["value"]))
							return {
								"flow": False,
								"success": False,
								"data": Flows
							}

						req.RequestParser.request_body.update("data"+separator+name.format(**kwvars(Flows, FlowRules.get("environments")["value"])), get_newData(req.RequestParser.request_body.get("data"+separator+name)["value"], value), allow_new_key=RequestBody[name]["addNew"])
					except Exception as e:
						pass
			else:
				if type(RequestBody) == bytes:
					req.RequestParser.request_body.update("data", req.RequestParser.bytes_to_string(RequestBody).format(**kwvars(Flows, FlowRules.get("environments")["value"])))
				else:
					req.RequestParser.request_body.update("data", str(RequestBody).format(**kwvars(Flows, FlowRules.get("environments")["value"])))

				req.RequestParser.request_body.update("dataType", "unknown")


		if type(add_object) in [dict, OrderedDict] and reqNum in add_object:
			for obj in add_object[reqNum]:
				if obj == "QueryParams" and type(add_object[reqNum]["QueryParams"]) in [dict, OrderedDict]:
					for name, value in add_object[reqNum]["QueryParams"].items():
						req.RequestParser.request_queryParams.set(name, value)
				
				if obj == "HTTPHeaders" and type(add_object[reqNum]["HTTPHeaders"]) in [dict, OrderedDict]:
					for name, value in add_object[reqNum]["HTTPHeaders"].items():
						req.RequestParser.request_headers.set(name, value)
				
				if obj == "HTTPCookies" and type(add_object[reqNum]["HTTPCookies"]) in [dict, OrderedDict]:
					for name, value in add_object[reqNum]["HTTPCookies"].items():
						req.RequestParser.request_cookies.set(name, value)

				if obj == "RequestBody" and type(add_object[reqNum]["RequestBody"]) in [dict, OrderedDict]:
					for name, value in add_object[reqNum]["RequestBody"].items():
						req.RequestParser.request_body.set("data"+separator+name, value)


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
							req.RequestParser.request_paths.update(name, get_newData(req.RequestParser.request_paths.get(name)["value"], "{}{}".format(req.RequestParser.request_paths.get(name)["value"], value)))
						elif update_object_mode == "prepend":
							req.RequestParser.request_paths.update(name, get_newData(req.RequestParser.request_paths.get(name)["value"], "{}{}".format(value, req.RequestParser.request_paths.get(name)["value"])))
						else:
							req.RequestParser.request_paths.update(name, get_newData(req.RequestParser.request_paths.get(name)["value"], value))

				if obj == "QueryParams" and type(update_object[reqNum]["QueryParams"]) in [dict, OrderedDict]:
					for name, value in update_object[reqNum]["QueryParams"].items():
						if update_object_mode == "append":
							req.RequestParser.request_queryParams.update(name, get_newData(req.RequestParser.request_queryParams.get(name)["value"], "{}{}".format(req.RequestParser.request_queryParams.get(name)["value"], value)))
						elif update_object_mode == "prepend":
							req.RequestParser.request_queryParams.update(name, get_newData(req.RequestParser.request_queryParams.get(name)["value"], "{}{}".format(value, req.RequestParser.request_queryParams.get(name)["value"])))
						else:
							req.RequestParser.request_queryParams.update(name, get_newData(req.RequestParser.request_queryParams.get(name)["value"], value))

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
							req.RequestParser.request_headers.update(name, get_newData(req.RequestParser.request_headers.get(name)["value"], "{}{}".format(req.RequestParser.request_headers.get(name)["value"], value)))
						elif update_object_mode == "prepend":
							req.RequestParser.request_headers.update(name, get_newData(req.RequestParser.request_headers.get(name)["value"], "{}{}".format(value, req.RequestParser.request_headers.get(name)["value"])))
						else:
							req.RequestParser.request_headers.update(name, get_newData(req.RequestParser.request_headers.get(name)["value"], value))
				
				if obj == "HTTPCookies" and type(update_object[reqNum]["HTTPCookies"]) in [dict, OrderedDict]:
					for name, value in update_object[reqNum]["HTTPCookies"].items():
						if update_object_mode == "append":
							req.RequestParser.request_cookies.update(name, get_newData(req.RequestParser.request_cookies.get(name)["value"], "{}{}".format(req.RequestParser.request_cookies.get(name)["value"], value)))
						elif update_object_mode == "prepend":
							req.RequestParser.request_cookies.update(name, get_newData(req.RequestParser.request_cookies.get(name)["value"], "{}{}".format(value, req.RequestParser.request_cookies.get(name)["value"])))
						else:
							req.RequestParser.request_cookies.update(name, get_newData(req.RequestParser.request_cookies.get(name)["value"], value))
				
				if obj == "RequestBody":
					if type(update_object[reqNum]["RequestBody"]) in [dict, OrderedDict]:
						for name, value in update_object[reqNum]["RequestBody"].items():
							if update_object_mode == "append":
								req.RequestParser.request_body.update("data"+separator+name, get_newData(req.RequestParser.request_body.get("data"+separator+name)["value"], "{}{}".format(req.RequestParser.request_body.get("data"+separator+name)["value"], value)))
							elif update_object_mode == "prepend":
								req.RequestParser.request_body.update("data"+separator+name, get_newData(req.RequestParser.request_body.get("data"+separator+name)["value"], "{}{}".format(value, req.RequestParser.request_body.get("data"+separator+name)["value"])))
							else:
								req.RequestParser.request_body.update("data"+separator+name, get_newData(req.RequestParser.request_body.get("data"+separator+name)["value"], value))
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
						req.RequestParser.request_queryParams.delete(name)
				
				if obj == "HTTPHeaders" and type(delete_object[reqNum]["HTTPHeaders"]) == list:
					for name in delete_object[reqNum]["HTTPHeaders"]:
						req.RequestParser.request_headers.delete(name)
				
				if obj == "HTTPCookies" and type(delete_object[reqNum]["HTTPCookies"]) == list:
					for name in delete_object[reqNum]["HTTPCookies"]:
						req.RequestParser.request_cookies.delete(name)
				
				if obj == "RequestBody" and type(delete_object[reqNum]["RequestBody"]) == list:
					for name in delete_object[reqNum]["RequestBody"]:
						req.RequestParser.request_body.delete("data"+separator+name)


		Scheme = FlowRules.get("ConfigFlow")["value"][reqNum]["Scheme"]
		Host = FlowRules.get("ConfigFlow")["value"][reqNum]["Host"]
		Port = FlowRules.get("ConfigFlow")["value"][reqNum]["Port"]
		Flows[reqNum] = req.sendRequest(Host, Port, Scheme, ReqTimeout=ReqTimeout, update_content_length=update_content_length, proxy_server=proxy_server)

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
				run_results = run_flows(FlowRules.get("AutoLogin||ObtainSessionToken_FlowRules")["value"], ReqTimeout=ReqTimeout, ReqDelaytime=ReqDelaytime, sleeptime=sleeptime, separator=separator, parse_index=parse_index, dupSign_start=dupSign_start, dupSign_end=dupSign_end, ordered_dict=ordered_dict, proxy_server=proxy_server)
				if run_results["flow"] and run_results["success"]:
					Flows_AutoLogin = run_results["data"]
					for k,v in FlowRules.get("AutoLogin||Extractors")["value"].items():
						AUTO_LOGIN[k] = eval(v)
					i -= 1
					reqNum = str(i+1)
				else:
					return {
						"flow": False,
						"success": False,
						"data": Flows
					}

		if reqNum == str(total_rawReq) and FlowRules.get("PATTERN_SuccessFlow")["value"] != "JSON_DUPLICATE_KEYS_ERROR" and type(FlowRules.get("PATTERN_SuccessFlow")["value"]) == str:
			PATTERN_SuccessFlow = FlowRules.get("PATTERN_SuccessFlow")["value"]
			if type(Flows[reqNum]["rawResponse"]) == bytes:
				PATTERN_SuccessFlow = PATTERN_SuccessFlow.encode()

			if not re.search(PATTERN_SuccessFlow, Flows[reqNum]["rawResponse"]):
				if verbose: print("\x1b[1;31m[-] THE REQUEST FLOW HAS NOT BEEN COMPLETED SUCCESSFULLY. PLEASE CHECK AGAIN.\x1b[0m")
				return {
					"flow": True,
					"success": False,
					"data": Flows
				}

			if verbose: print("\x1b[1;34m[+] THE REQUEST FLOW HAS BEEN COMPLETED SUCCESSFULLY.\x1b[0m")

		time.sleep(ReqDelaytime)
		i += 1

	return {
		"flow": True,
		"success": True,
		"data": Flows
	}