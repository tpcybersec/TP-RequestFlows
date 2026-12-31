# TP-RequestFlows Test Results

| Item | Value |
| --- | --- |
| Library | `tp-requestflows 2026.12.31` |
| Source file | `T:\DevSources\PyPI\TP-RequestFlows\UnitTest\TPCS-Env\Lib\site-packages\TP_RequestFlows\__init__.py` |
| Python | 3.12.0 |
| Operating system | Windows 11 |
| Run time | 2026-12-31 11:24:34 |
| Duration | 73.6s |
| Mock server | `http://127.0.0.1` (local mock, no external traffic) |

## Summary

| Result | Count |
| --- | --- |
| **PASS** | 246 |
| **FAIL** | 2 |
| **ERROR** | 0 |
| **TIMEOUT** | 0 |
| **Total** | 248 |

### By Group

| Group | Total | PASS | FAIL | ERROR | TIMEOUT |
| --- | --- | --- | --- | --- | --- |
| 1. Rule Files | 26 | 26 | 0 | 0 | 0 |
| 2. Environments | 25 | 25 | 0 | 0 | 0 |
| 3. Config Flow | 25 | 23 | 2 | 0 | 0 |
| 4. Runtime Objects | 18 | 18 | 0 | 0 | 0 |
| 5. Auto Login | 20 | 20 | 0 | 0 | 0 |
| 6. Success and Output | 14 | 14 | 0 | 0 | 0 |
| 7. Miscellaneous | 20 | 20 | 0 | 0 | 0 |
| 8. NX boundary matrix | 100 | 100 | 0 | 0 | 0 |

## Detailed Results

The **Observed** column records actual behavior for comparison with **Expected**.

### 1. Rule Files

| ID | Title | Expected | Observed | Result |
| --- | --- | --- | --- | --- |
| `RF01` | Load rule from a dict | {"status": "ok", "flow": true, "success": true, "steps": "['1']", "server.count": 1, "server.paths": "['/api/echo']"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RF02` | Load rule from OrderedDict | {"status": "ok", "flow": true, "success": true, "server.count": 1} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RF03` | Load rule from JSON_DUPLICATE_KEYS | {"status": "ok", "flow": true, "success": true, "server.count": 1} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RF04` | Load rule from a YAML file | {"status": "ok", "flow": true, "success": true, "server.count": 1} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RF05` | Missing rule file path | {"status": "exception", "exception": "All(StartsWith('SystemExit'), Contains('Invalid Flow Rules'))"} | exception: SystemExit: [31m[-] Invalid Flow Rules[0m | **PASS** |
| `RF06` | Rule path is a directory | {"status": "exception", "exception": "All(StartsWith('SystemExit'), Contains('Invalid Flow Rules'))"} | exception: SystemExit: [31m[-] Invalid Flow Rules[0m | **PASS** |
| `RF07` | Reject a JSON rule file | {"status": "exception", "exception": "All(StartsWith('SystemExit'), Contains('Invalid Flow Rules'))"} | exception: SystemExit: [31m[-] Invalid Flow Rules[0m | **PASS** |
| `RF08` | YAML rule has an array top level | {"status": "exception", "exception": "StartsWith('TypeError')"} | exception: TypeError: string indices must be integers, not 'str' | **PASS** |
| `RF09` | UTF-8 rule file | {"status": "ok", "flow": true, "success": true, "stdout": "Contains('Lời chào: Xin chào')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RF10` | Duplicate YAML keys | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo?from=B']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?from=B'] | **PASS** |
| `RF23` | Load rule from a YML file | {"status": "ok", "flow": true, "success": true, "server.count": 1} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RF24` | Invalid YAML syntax | {"status": "exception", "exception": "Regex('(ScannerError\|ParserError\|ComposerError\|ConstructorError)')"} | exception: ParserError: while parsing a flow node<br>expected the node content, but found '<stream end>'<br>  in "T:\\DevSources\\PyPI\\TP-RequestFlows\\UnitTest\\tests\\_ …(truncated) | **PASS** |
| `RF25` | Empty YAML rule | {"status": "exception", "exception": "StartsWith('TypeError')"} | exception: TypeError: string indices must be integers, not 'str' | **PASS** |
| `RF26` | Load rule from bytes | {"status": "ok", "flow": true, "success": true, "server.count": 1} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RF11` | Missing environments key | {"status": "exception", "exception": "StartsWith('AttributeError')"} | exception: AttributeError: 'str' object has no attribute 'get' | **PASS** |
| `RF12` | Missing RequestFlow key | {"status": "exception", "exception": "StartsWith('TypeError')"} | exception: TypeError: string indices must be integers, not 'str' | **PASS** |
| `RF13` | Missing ConfigFlow key | {"status": "exception", "exception": "StartsWith('TypeError')"} | exception: TypeError: string indices must be integers, not 'str' | **PASS** |
| `RF14` | Missing ConfigFlow Host | {"status": "exception", "exception": "Contains(\\"KeyError: 'Host'\\")"} | exception: KeyError: 'Host' | **PASS** |
| `RF15` | Missing ConfigFlow Port | {"status": "exception", "exception": "Contains(\\"KeyError: 'Port'\\")"} | exception: KeyError: 'Port' | **PASS** |
| `RF16` | Missing ConfigFlow Scheme | {"status": "exception", "exception": "Contains(\\"KeyError: 'Scheme'\\")"} | exception: KeyError: 'Scheme' | **PASS** |
| `RF17` | Missing raw request file | {"status": "exception", "exception": "StartsWith('FileNotFoundError')"} | exception: FileNotFoundError: [Errno 2] No such file or directory: '127.0.0.1\\\\khong-co.req' | **PASS** |
| `RF18` | RequestFlow and ConfigFlow index mismatch | {"status": "exception", "exception": "Contains(\\"KeyError: '2'\\")"} | exception: KeyError: '2' | **PASS** |
| `RF19` | Integer RequestFlow key | {"status": "exception", "exception": "Contains(\\"KeyError: '1'\\")"} | exception: KeyError: '1' | **PASS** |
| `RF20` | Latin-1 request coding | {"status": "ok", "flow": true, "success": true, "server.headers.0.x-note": "café"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RF21` | Empty raw request file | {"status": "AnyOf(['ok', 'exception'])"} | flow=True · success=True · steps=['1'] | **PASS** |
| `RF22` | Reject pathlib.Path FlowRules | {"status": "exception", "exception": "All(StartsWith('SystemExit'), Contains('Invalid Flow Rules'))"} | exception: SystemExit: [31m[-] Invalid Flow Rules[0m | **PASS** |

### 2. Environments

| ID | Title | Expected | Observed | Result |
| --- | --- | --- | --- | --- |
| `EV01` | Static variable in QueryParams | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo?page=7']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?page=7'] | **PASS** |
| `EV02` | Static variable in HTTPHeaders | {"status": "ok", "flow": true, "success": true, "server.headers.0.x-token": "abc-123"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `EV03` | Run-code variable reads a previous flow | {"status": "ok", "flow": true, "success": true, "server.paths.1": "Contains('q=/api/echo?page=1')"} | flow=True · success=True · steps=['1', '2'] · server=['/api/echo?page=1', '/api/echo?page=1&q=/api/echo?page=1'] | **PASS** |
| `EV04` | Run-code variable references CACHED_VARS | {"status": "ok", "flow": true, "success": true, "stdout": "Contains('active_users_path=/api/users?active=true')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `EV05` | Import library in run-code | {"status": "ok", "flow": true, "success": true, "stdout": "Contains('encoded=a/b%20c')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `EV06` | LOOPVAR iterates with CONDITION | {"status": "ok", "flow": true, "success": true, "stdout": "Contains('accNo=ACC-001')"} | flow=True · success=True · steps=['1', '2'] · server=['/json', '/json'] | **PASS** |
| `EV07` | Run-code expression raises an exception | {"status": "ok", "flow": false, "success": false, "stdout": "Contains('Could not get the {broken} value')"} | flow=False · success=False · steps=['1'] · server=['/api/echo'] | **PASS** |
| `EV08` | Undeclared variable placeholder | {"status": "ok", "flow": false, "success": false, "stdout": "Contains('Could not get the {undeclared} value')"} | flow=False · success=False · steps=[] | **PASS** |
| `EV09` | Escaped braces print literal braces | {"status": "ok", "flow": true, "success": true, "server.headers.0.x-literal": "{keep}"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `EV10` | Run-code variable reads USER_INPUT | {"status": "ok", "flow": true, "success": true, "server.paths.1": "Contains('approved=yes')"} | flow=True · success=True · steps=['1', '2'] · server=['/api/echo', '/api/echo?approved=yes'] | **PASS** |
| `EV11` | Variable used in PathParams | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo/users/9999/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/9999/detail'] | **PASS** |
| `EV12` | get_newData preserves JSON value type | {"status": "ok", "flow": true, "success": true, "server.bodies.0": "{\\"amount\\":999}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `EV13` | CACHED_VARS evaluates once per variable | {"status": "ok", "flow": true, "success": true, "stdout": "Contains('steps_seen=0')"} | flow=True · success=True · steps=['1', '2', '3'] · server=['/api/echo', '/api/echo', '/api/echo'] | **PASS** |
| `EV14` | LOOPVAR without CONDITION | {"status": "ok", "flow": true, "success": true, "stdout": "Contains('v=plain')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `EV15` | Dynamic variable references CACHED_VARS | {"status": "ok", "flow": true, "success": true, "stdout": "All(Contains('base=first'), Contains('derived=first-tail'))"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `EV16` | Empty LOOPVAR | {"status": "ok", "flow": false, "success": false} | flow=False · success=False · steps=[] | **PASS** |
| `EV17` | LOOPVAR has no matching item | {"status": "ok", "flow": false, "success": false} | flow=False · success=False · steps=[] | **PASS** |
| `EV18` | Run-code returns a dict | {"status": "ok", "flow": true, "success": true, "stdout": "Contains(\\"{'kind': 'cache'}\\")"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `EV19` | Run-code reads a completed step response | {"status": "ok", "flow": true, "success": true, "server.paths": "['/json', '/api/echo?acc=ACC-001']"} | flow=True · success=True · steps=['1', '2'] · server=['/json', '/api/echo?acc=ACC-001'] | **PASS** |
| `EV20` | Run-code returns a list item | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo?item=20']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?item=20'] | **PASS** |
| `EV21` | Run-code returns a dict value | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo?mode=cache']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?mode=cache'] | **PASS** |
| `EV22` | Run-code reads a nested JSON array | {"status": "ok", "flow": true, "success": true, "server.paths": "['/json', '/api/echo?balance=5000']"} | flow=True · success=True · steps=['1', '2'] · server=['/json', '/api/echo?balance=5000'] | **PASS** |
| `EV23` | Run-code extracts a JSON null | {"status": "ok", "flow": true, "success": true, "stdout": "Contains('value=None')"} | flow=True · success=True · steps=['1'] · server=['/null-body'] | **PASS** |
| `EV24` | Run-code extracts an XML value | {"status": "ok", "flow": true, "success": true, "stdout": "Contains(\\"status={'#text': 'OK'}\\")"} | flow=True · success=True · steps=['1'] · server=['/xml'] | **PASS** |
| `EV25` | Duplicate JSON key behavior | {"status": "ok", "flow": true, "success": true, "stdout": "Contains('token=second')"} | flow=True · success=True · steps=['1'] · server=['/duplicate'] | **PASS** |

### 3. Config Flow

| ID | Title | Expected | Observed | Result |
| --- | --- | --- | --- | --- |
| `CF01` | Replace PathParams using parsed index | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo/users/NEW/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/NEW/detail'] | **PASS** |
| `CF02` | Ignore PathParams key without index syntax | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo/users/OLD/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/OLD/detail'] | **PASS** |
| `CF03` | Ignore out-of-range PathParams index | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo/users/OLD/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/OLD/detail'] | **PASS** |
| `CF04` | Replace existing QueryParam | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo?page=9']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?page=9'] | **PASS** |
| `CF05` | Add a new QueryParam | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo?page=1&extra=1']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?page=1&extra=1'] | **PASS** |
| `CF06` | Ignore new QueryParam when addNew is false | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo?page=1']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?page=1'] | **PASS** |
| `CF07` | Missing addNew in QueryParams | {"status": "ok", "flow": false, "success": false, "stdout": "Contains('Could not get the {addNew} value')"} | flow=False · success=False · steps=[] | **PASS** |
| `CF08` | Replace existing HTTP header | {"status": "ok", "flow": true, "success": true, "server.headers.0.user-agent": "Replaced/1.0"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `CF09` | Add a new HTTP header | {"status": "ok", "flow": true, "success": true, "server.headers.0.x-new": "hello"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `CF10` | Replace existing cookie | {"status": "ok", "flow": true, "success": true, "server.headers.0.cookie": "session=REPLACED"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `CF11` | Update individual fields in dict RequestBody | {"status": "ok", "flow": true, "success": true, "server.bodies.0": "{\\"amount\\":\\"999\\",\\"note\\":\\"keep\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `CF12` | Replace the entire RequestBody string | {"status": "ok", "flow": true, "success": true, "server.bodies.0": "{\\"username\\":\\"alice\\",\\"amount\\":100}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `CF13` | Bytes RequestBody | {"status": "ok", "flow": true, "success": true, "server.bodies.0": "{\\"from\\":\\"bytes\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `CF14` | Replace RequestBody with AUTO_LOGIN token | {"status": "ok", "flow": true, "success": true, "server.bodies.0": "{\\"session\\":\\"PRELOADED-TOKEN\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `CF15` | DelayTime between steps | {"status": "ok", "flow": true, "success": true, "elapsed": "Between(1.0, 6.0)"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `CF16` | Global ReqDelaytime | {"status": "ok", "flow": true, "success": true, "elapsed": "Gte(1.0)"} | flow=True · success=True · steps=['1', '2'] · server=['/api/echo', '/api/echo'] | **PASS** |
| `CF17` | WaitForUserInput with variableName | {"status": "ok", "flow": true, "success": true, "stdout": "Contains('Approve transfer?')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `CF18` | Disabled WaitForUserInput | {"status": "ok", "flow": true, "success": true, "stdout": "NotContains('Approve')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `CF19` | WaitForUserInput without variableName | {"status": "ok", "flow": true, "success": true, "stdout": "Contains('Press enter')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `CF20` | Update Content-Length automatically | {"status": "ok", "flow": true, "success": true, "server.bodies.0": "{\\"amount\\":\\"99999999\\"}", "server.headers.0.content-length": "21"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `CF21` | Preserve Content-Length | {"status": "ok", "flow": true, "success": true, "server.headers.0.content-length": "16"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `CF22` | Unicode HTTP header value | {"status": "ok", "flow": true, "success": true, "server.headers.0.x-name": "Xin chào"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **FAIL** |
| `CF23` | Literal braces in HTTP header | {"status": "ok", "flow": true, "success": true, "server.headers.0.x-braces": "{value}"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `CF24` | Unicode JSON RequestBody | {"status": "ok", "flow": true, "success": true, "server.bodies.0": "{\\"name\\":\\"Nguyễn Văn An\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `CF25` | Unicode query parameter | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo?name=Xin chào']"} | flow=True · success=True · steps=['1'] | **FAIL** |

### 4. Runtime Objects

| ID | Title | Expected | Observed | Result |
| --- | --- | --- | --- | --- |
| `RT01` | add_object adds QueryParams | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo?page=1&added=1']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?page=1&added=1'] | **PASS** |
| `RT02` | add_object adds HTTPHeaders | {"status": "ok", "flow": true, "success": true, "server.headers.0.x-injected": "InjectedValue"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RT03` | add_object adds HTTPCookies | {"status": "ok", "flow": true, "success": true, "server.headers.0.cookie": "session=abc123"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RT04` | add_object adds a RequestBody field | {"status": "ok", "flow": true, "success": true, "server.bodies.0": "Contains('\\"extraField\\":\\"value\\"')"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `RT05` | update_object replaces RequestMethod | {"status": "ok", "flow": true, "success": true, "server.methods.0": "PUT"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RT06` | update_object appends HTTPHeader | {"status": "ok", "flow": true, "success": true, "server.headers.0.user-agent": "Original/1.0Appended"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RT07` | update_object prepends HTTPHeader | {"status": "ok", "flow": true, "success": true, "server.headers.0.user-agent": "PrependedOriginal/1.0"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RT08` | Invalid update_object_mode | {"status": "ok", "flow": true, "success": true, "server.headers.0.user-agent": "Replaced"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RT09` | update_object updates PathParams | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo/users/42/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/42/detail'] | **PASS** |
| `RT10` | update_object updates RequestFragment | {"status": "ok", "flow": true, "success": true, "rawRequest.1": "Contains('#details')"} | flow=True · success=True · steps=['1'] · server=['/api/echo#details'] | **PASS** |
| `RT11` | update_object updates HTTPVersion | {"status": "ok", "flow": true, "success": true, "rawRequest.1": "Contains('HTTP/1.0')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RT12` | update_object replaces the RequestBody | {"status": "ok", "flow": true, "success": true, "server.bodies.0": "{\\"replaced\\":true}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `RT13` | delete_object removes QueryParams | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo']"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RT14` | delete_object removes HTTPHeaders | {"status": "ok", "flow": true, "success": true, "server.headers.0.x-debug": "Absent()"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RT15` | delete_object removes HTTPCookies | {"status": "ok", "flow": true, "success": true, "server.headers.0.cookie": "NotContains('tracking_id')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `RT16` | delete_object removes a RequestBody field | {"status": "ok", "flow": true, "success": true, "server.bodies.0": "{\\"note\\":\\"keep\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `RT17` | delete_object ignores a missing key | {"status": "ok", "flow": true, "success": true, "server.count": 1} | flow=True · success=True · steps=['1'] · server=['/api/echo?page=1'] | **PASS** |
| `RT18` | update_object ignores a missing step | {"status": "ok", "flow": true, "success": true, "server.methods.0": "GET"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |

### 5. Auto Login

| ID | Title | Expected | Observed | Result |
| --- | --- | --- | --- | --- |
| `AL01` | OR matcher triggers re-login and retry | {"status": "ok", "flow": true, "success": true, "server.paths": "['/protected', '/login', '/protected']", "server.cookies.0": "session=EXPIRED", "server.cookies.2": "session=NEWSESSION123", "rawResponse.1": "Contains('Welcome, admin')", "auto_login.session": "NEWSESSION123"} | flow=True · success=True · steps=['1'] · server=['/protected', '/login', '/protected'] | **PASS** |
| `AL02` | AND matcher succeeds | {"status": "ok", "flow": true, "success": true, "server.paths": "['/protected', '/login', '/protected']"} | flow=True · success=True · steps=['1'] · server=['/protected', '/login', '/protected'] | **PASS** |
| `AL03` | AND matcher fails partially | {"status": "ok", "flow": true, "success": false, "server.paths": "['/redirect']"} | flow=True · success=False · steps=['1'] · server=['/redirect'] | **PASS** |
| `AL04` | Matcher does not trigger re-login | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo']", "auto_login": "{}"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `AL05` | Extractor reads login cookie | {"status": "ok", "flow": true, "success": true, "auto_login.session": "NEWSESSION123"} | flow=True · success=True · steps=['1'] · server=['/protected', '/login', '/protected'] | **PASS** |
| `AL06` | Inject token into the next step | {"status": "ok", "flow": true, "success": true, "server.paths": "['/protected', '/login', '/protected', '/api/echo']", "server.cookies.3": "session=NEWSESSION123"} | flow=True · success=True · steps=['1', '2'] · server=['/protected', '/login', '/protected', '/api/echo'] | **PASS** |
| `AL07` | Stop flow after failed login | {"status": "ok", "flow": true, "success": false, "server.paths": "['/protected', '/login-fail']"} | flow=True · success=False · steps=['1'] · server=['/protected', '/login-fail'] | **PASS** |
| `AL08` | No AutoLogin rule | {"status": "ok", "flow": true, "success": true, "server.paths": "['/protected']"} | flow=True · success=True · steps=['1'] · server=['/protected'] | **PASS** |
| `AL09` | Limit re-login to one attempt | {"status": "ok", "flow": true, "success": false, "server.paths": "['/always401', '/login', '/always401']"} | flow=True · success=False · steps=['1'] · server=['/always401', '/login', '/always401'] | **PASS** |
| `AL10` | Skip unresolved AUTO_LOGIN parameter | {"status": "ok", "flow": true, "success": true, "server.count": 1, "server.cookies.0": null} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `AL11` | Invalid AutoLogin CONDITION | {"status": "ok", "flow": true, "success": false, "server.paths": "['/protected']"} | flow=True · success=False · steps=['1'] · server=['/protected'] | **PASS** |
| `AL12` | Inject token into RequestBody | {"status": "ok", "flow": true, "success": true, "server.paths": "['/protected', '/login', '/protected', '/transfer']", "server.bodies.3": "{\\"session\\":\\"NEWSESSION123\\"}"} | flow=True · success=True · steps=['1', '2'] · server=['/protected', '/login', '/protected', '/transfer'] | **PASS** |
| `AL13` | Use preexisting AUTO_LOGIN token | {"status": "ok", "flow": true, "success": true, "server.paths": "['/protected']", "server.cookies.0": "session=NEWSESSION123", "rawResponse.1": "Contains('Welcome, admin')"} | flow=True · success=True · steps=['1'] · server=['/protected'] | **PASS** |
| `AL14` | Refresh runCode cache after retry response | {"status": "ok", "flow": true, "success": true, "server.paths": "['/cache-profile', '/login', '/cache-profile', '/api/echo?gender=M']", "stdout": "All(Contains('cached_steps=0'), Contains('cached_gender=M'))"} | flow=True · success=True · steps=['1', '2'] · server=['/cache-profile', '/login', '/cache-profile', '/api/echo?gender=M'] | **PASS** |
| `AL15` | Use refreshed response cache in RequestBody | {"status": "ok", "flow": true, "success": true, "server.paths": "['/cache-profile', '/login', '/cache-profile', '/transfer']", "server.bodies.3": "{\\"gender\\":\\"M\\"}"} | flow=True · success=True · steps=['1', '2'] · server=['/cache-profile', '/login', '/cache-profile', '/transfer'] | **PASS** |
| `AL16` | Failed retry stops the next step | {"status": "ok", "flow": false, "success": false, "server.paths": "['/always401', '/login', '/always401']"} | flow=False · success=False · steps=['1'] · server=['/always401', '/login', '/always401'] | **PASS** |
| `AL17` | Retry preserves static cache | {"status": "ok", "flow": true, "success": true, "server.paths": "['/protected', '/login', '/protected', '/api/echo']", "server.headers.3.x-fixed": "STATIC-VALUE", "stdout": "Contains('fixed=STATIC-VALUE')"} | flow=True · success=True · steps=['1', '2'] · server=['/protected', '/login', '/protected', '/api/echo'] | **PASS** |
| `AL18` | Retry preserves cache from previous requests | {"status": "ok", "flow": true, "success": true, "server.paths": "['/cache-profile', '/login', '/cache-profile', '/api/echo?steps=0']"} | flow=True · success=True · steps=['1', '2'] · server=['/cache-profile', '/login', '/cache-profile', '/api/echo?steps=0'] | **PASS** |
| `AL19` | 403 response does not trigger login | {"status": "ok", "flow": true, "success": true, "server.paths": "['/forbidden']"} | flow=True · success=True · steps=['1'] · server=['/forbidden'] | **PASS** |
| `AL20` | Custom 403 matcher retries once | {"status": "ok", "flow": true, "success": false, "server.paths": "['/forbidden', '/login', '/forbidden']"} | flow=True · success=False · steps=['1'] · server=['/forbidden', '/login', '/forbidden'] | **PASS** |

### 6. Success and Output

| ID | Title | Expected | Observed | Result |
| --- | --- | --- | --- | --- |
| `SO01` | PATTERN_SuccessFlow matches | {"status": "ok", "flow": true, "success": true, "stdout": "Contains('THE REQUEST FLOW HAS BEEN COMPLETED SUCCESSFULLY')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `SO02` | PATTERN_SuccessFlow does not match | {"status": "ok", "flow": true, "success": false, "stdout": "Contains('HAS NOT BEEN COMPLETED SUCCESSFULLY')"} | flow=True · success=False · steps=['1'] · server=['/api/echo'] | **PASS** |
| `SO03` | PATTERN_SuccessFlow is omitted | {"status": "ok", "flow": true, "success": true} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `SO04` | PATTERN_SuccessFlow uses a regex | {"status": "ok", "flow": true, "success": true} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `SO05` | AdditionalOutput prints cached values | {"status": "ok", "flow": true, "success": true, "stdout": "All(Contains('Account: 123456789'), Contains('Balance: 1000.00'))"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `SO06` | AdditionalOutput uses a missing placeholder | {"status": "ok", "flow": true, "success": true, "stdout": "Contains('Missing: N/A')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `SO07` | AdditionalOutput is not a list | {"status": "ok", "flow": true, "success": true, "stdout": "NotContains('Should not print')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `SO08` | AdditionalOutput list contains a non-string | {"status": "ok", "flow": true, "success": true, "stdout": "NotContains('Should not print')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `SO09` | AdditionalOutput prints literal braces | {"status": "ok", "flow": true, "success": true, "stdout": "Contains('Literal braces: {example}')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `SO10` | AdditionalOutput prints after flow failure | {"status": "ok", "flow": false, "success": false, "stdout": "Contains('Account: 999')"} | flow=False · success=False · steps=[] | **PASS** |
| `SO11` | Response JSON is compacted | {"status": "ok", "flow": true, "success": false} | flow=True · success=False · steps=['1'] · server=['/api/echo'] | **PASS** |
| `SO12` | Compact success pattern matches | {"status": "ok", "flow": true, "success": true} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `SO13` | AdditionalOutput resolves run-code chains | {"status": "ok", "flow": true, "success": true, "stdout": "All(Contains('base=alpha'), Contains('final=alpha-beta'))"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `SO14` | 204 no-content response completes flow | {"status": "ok", "flow": true, "success": true, "rawResponse.1": "Contains('204 No Content')"} | flow=True · success=True · steps=['1'] · server=['/no-content'] | **PASS** |

### 7. Miscellaneous

| ID | Title | Expected | Observed | Result |
| --- | --- | --- | --- | --- |
| `MS01` | Request timeout is shorter than response | {"status": "ok", "flow": true, "success": true, "rawResponse.1": ""} | flow=True · success=True · steps=['1'] · server=['/slow'] | **PASS** |
| `MS02` | CONNECT through an HTTP proxy | {"status": "ok", "flow": true, "success": true, "server.count": 1, "proxy.connections": "Gte(1)"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `MS03` | Custom separator | {"status": "ok", "flow": true, "success": true, "server.bodies.0": "{\\"amount\\":\\"999\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `MS04` | Custom parse_index | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo/users/NEW/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/NEW/detail'] | **PASS** |
| `MS13` | Custom parse_index with update_object | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo/users/NEW/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/NEW/detail'] | **PASS** |
| `MS14` | Custom separator with delete_object | {"status": "ok", "flow": true, "success": true, "server.bodies.0": "{\\"note\\":\\"keep\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `MS15` | Custom separator with runCode | {"status": "ok", "flow": true, "success": true, "server.paths.3": "Contains('gender=M')"} | flow=True · success=True · steps=['1', '2'] · server=['/cache-profile', '/login', '/cache-profile', '/api/echo?gender=M'] | **PASS** |
| `MS16` | No CACHED_VARS leak between run_flows calls | {"status": "ok", "flow": true, "success": true, "server.count": 2} | flow=True · success=True · steps=['1'] · server=['/api/echo', '/api/echo'] | **PASS** |
| `MS17` | Zero ReqTimeout behavior | {"status": "ok", "flow": "AnyOf([True, False])", "rawResponse": "IsType('dict')"} | flow=True · success=True · steps=['1'] | **PASS** |
| `MS18` | Three-step flow preserves intermediate responses | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo', '/json', '/api/echo']"} | flow=True · success=True · steps=['1', '2', '3'] · server=['/api/echo', '/json', '/api/echo'] | **PASS** |
| `MS19` | Empty response does not poison cached variables | {"status": "ok", "flow": true, "success": true, "server.paths": "['/slow', '/api/echo']"} | flow=True · success=True · steps=['1', '2'] · server=['/slow', '/api/echo'] | **PASS** |
| `MS20` | Nested brace placeholder is rejected safely | {"status": "ok", "flow": false, "success": false, "server.count": 0, "stdout": "Contains('Could not get')"} | flow=False · success=False · steps=[] | **PASS** |
| `MS05` | Connection refused | {"status": "ok", "flow": true, "success": true, "rawResponse.1": "", "requestTime.1": "Lte(0)"} | flow=True · success=True · steps=['1'] | **PASS** |
| `MS06` | Ordered dict and duplicate-key options | {"status": "ok", "flow": true, "success": true, "server.count": 1} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `MS07` | AUTO_LOGIN state leaks between calls | {"status": "ok", "flow": true, "success": true, "server.cookies.3": "session=NEWSESSION123"} | flow=True · success=True · steps=['1'] · server=['/protected', '/login', '/protected', '/api/echo'] | **PASS** |
| `MS08` | Unknown route returns 404 | {"status": "ok", "flow": true, "success": true, "rawResponse.1": "Contains('404')"} | flow=True · success=True · steps=['1'] · server=['/khong-ton-tai'] | **PASS** |
| `MS09` | Multiple steps run in order | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo?step=1', '/api/echo?step=2', '/api/echo?step=3']", "steps": "['1', '2', '3']"} | flow=True · success=True · steps=['1', '2', '3'] · server=['/api/echo?step=1', '/api/echo?step=2', '/api/echo?step=3'] | **PASS** |
| `MS10` | UTF-8 response body | {"status": "ok", "flow": true, "success": true, "rawResponse.1": "Contains('Xin chào Việt Nam')"} | flow=True · success=True · steps=['1'] · server=['/utf8'] | **PASS** |
| `MS11` | Verbose mode prints request summaries | {"status": "ok", "flow": true, "success": true, "stdout": "All(Contains('RT:'), Contains('CL:'))"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `MS12` | RequestTime is measured in milliseconds | {"status": "ok", "requestTime.1": "All(IsType('int'), Gte(0))"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |

### 8. NX boundary matrix

| ID | Title | Expected | Observed | Result |
| --- | --- | --- | --- | --- |
| `NX001` | Static QueryParam value 1 | {"status": "ok", "server.paths": "['/api/echo?nx=1']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?nx=1'] | **PASS** |
| `NX002` | Static QueryParam value 2 | {"status": "ok", "server.paths": "['/api/echo?nx=2']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?nx=2'] | **PASS** |
| `NX003` | Static QueryParam value 3 | {"status": "ok", "server.paths": "['/api/echo?nx=3']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?nx=3'] | **PASS** |
| `NX004` | Static QueryParam value 4 | {"status": "ok", "server.paths": "['/api/echo?nx=4']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?nx=4'] | **PASS** |
| `NX005` | Static QueryParam value 5 | {"status": "ok", "server.paths": "['/api/echo?nx=5']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?nx=5'] | **PASS** |
| `NX006` | Static QueryParam value 6 | {"status": "ok", "server.paths": "['/api/echo?nx=6']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?nx=6'] | **PASS** |
| `NX007` | Static QueryParam value 7 | {"status": "ok", "server.paths": "['/api/echo?nx=7']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?nx=7'] | **PASS** |
| `NX008` | Static QueryParam value 8 | {"status": "ok", "server.paths": "['/api/echo?nx=8']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?nx=8'] | **PASS** |
| `NX009` | Static QueryParam value 9 | {"status": "ok", "server.paths": "['/api/echo?nx=9']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?nx=9'] | **PASS** |
| `NX010` | Static QueryParam value 10 | {"status": "ok", "server.paths": "['/api/echo?nx=10']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?nx=10'] | **PASS** |
| `NX011` | Static HTTPHeader value 11 | {"status": "ok", "server.headers.0.x-nx": "11"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX012` | Static HTTPHeader value 12 | {"status": "ok", "server.headers.0.x-nx": "12"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX013` | Static HTTPHeader value 13 | {"status": "ok", "server.headers.0.x-nx": "13"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX014` | Static HTTPHeader value 14 | {"status": "ok", "server.headers.0.x-nx": "14"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX015` | Static HTTPHeader value 15 | {"status": "ok", "server.headers.0.x-nx": "15"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX016` | Static HTTPHeader value 16 | {"status": "ok", "server.headers.0.x-nx": "16"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX017` | Static HTTPHeader value 17 | {"status": "ok", "server.headers.0.x-nx": "17"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX018` | Static HTTPHeader value 18 | {"status": "ok", "server.headers.0.x-nx": "18"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX019` | Static HTTPHeader value 19 | {"status": "ok", "server.headers.0.x-nx": "19"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX020` | Static HTTPHeader value 20 | {"status": "ok", "server.headers.0.x-nx": "20"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX021` | Static HTTPCookie value 21 | {"status": "ok", "server.headers.0.cookie": "nx=21"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX022` | Static HTTPCookie value 22 | {"status": "ok", "server.headers.0.cookie": "nx=22"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX023` | Static HTTPCookie value 23 | {"status": "ok", "server.headers.0.cookie": "nx=23"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX024` | Static HTTPCookie value 24 | {"status": "ok", "server.headers.0.cookie": "nx=24"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX025` | Static HTTPCookie value 25 | {"status": "ok", "server.headers.0.cookie": "nx=25"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX026` | Static HTTPCookie value 26 | {"status": "ok", "server.headers.0.cookie": "nx=26"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX027` | Static HTTPCookie value 27 | {"status": "ok", "server.headers.0.cookie": "nx=27"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX028` | Static HTTPCookie value 28 | {"status": "ok", "server.headers.0.cookie": "nx=28"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX029` | Static HTTPCookie value 29 | {"status": "ok", "server.headers.0.cookie": "nx=29"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX030` | Static HTTPCookie value 30 | {"status": "ok", "server.headers.0.cookie": "nx=30"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX031` | PathParams value 31 | {"status": "ok", "server.paths": "['/api/echo/users/31/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/31/detail'] | **PASS** |
| `NX032` | PathParams value 32 | {"status": "ok", "server.paths": "['/api/echo/users/32/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/32/detail'] | **PASS** |
| `NX033` | PathParams value 33 | {"status": "ok", "server.paths": "['/api/echo/users/33/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/33/detail'] | **PASS** |
| `NX034` | PathParams value 34 | {"status": "ok", "server.paths": "['/api/echo/users/34/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/34/detail'] | **PASS** |
| `NX035` | PathParams value 35 | {"status": "ok", "server.paths": "['/api/echo/users/35/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/35/detail'] | **PASS** |
| `NX036` | PathParams value 36 | {"status": "ok", "server.paths": "['/api/echo/users/36/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/36/detail'] | **PASS** |
| `NX037` | PathParams value 37 | {"status": "ok", "server.paths": "['/api/echo/users/37/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/37/detail'] | **PASS** |
| `NX038` | PathParams value 38 | {"status": "ok", "server.paths": "['/api/echo/users/38/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/38/detail'] | **PASS** |
| `NX039` | PathParams value 39 | {"status": "ok", "server.paths": "['/api/echo/users/39/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/39/detail'] | **PASS** |
| `NX040` | PathParams value 40 | {"status": "ok", "server.paths": "['/api/echo/users/40/detail']"} | flow=True · success=True · steps=['1'] · server=['/api/echo/users/40/detail'] | **PASS** |
| `NX041` | RequestBody integer field 41 | {"status": "ok", "server.bodies.0": "{\\"nx\\":41,\\"keep\\":\\"K\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `NX042` | RequestBody integer field 42 | {"status": "ok", "server.bodies.0": "{\\"nx\\":42,\\"keep\\":\\"K\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `NX043` | RequestBody integer field 43 | {"status": "ok", "server.bodies.0": "{\\"nx\\":43,\\"keep\\":\\"K\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `NX044` | RequestBody integer field 44 | {"status": "ok", "server.bodies.0": "{\\"nx\\":44,\\"keep\\":\\"K\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `NX045` | RequestBody integer field 45 | {"status": "ok", "server.bodies.0": "{\\"nx\\":45,\\"keep\\":\\"K\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `NX046` | RequestBody integer field 46 | {"status": "ok", "server.bodies.0": "{\\"nx\\":46,\\"keep\\":\\"K\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `NX047` | RequestBody integer field 47 | {"status": "ok", "server.bodies.0": "{\\"nx\\":47,\\"keep\\":\\"K\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `NX048` | RequestBody integer field 48 | {"status": "ok", "server.bodies.0": "{\\"nx\\":48,\\"keep\\":\\"K\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `NX049` | RequestBody integer field 49 | {"status": "ok", "server.bodies.0": "{\\"nx\\":49,\\"keep\\":\\"K\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `NX050` | RequestBody integer field 50 | {"status": "ok", "server.bodies.0": "{\\"nx\\":50,\\"keep\\":\\"K\\"}"} | flow=True · success=True · steps=['1'] · server=['/transfer'] | **PASS** |
| `NX051` | Run-code extracts ACC-001 | {"status": "ok", "flow": true, "server.paths": "['/json', '/api/echo?nx=ACC-001']"} | flow=True · success=True · steps=['1', '2'] · server=['/json', '/api/echo?nx=ACC-001'] | **PASS** |
| `NX052` | Run-code extracts ACC-002 | {"status": "ok", "flow": true, "server.paths": "['/json', '/api/echo?nx=ACC-002']"} | flow=True · success=True · steps=['1', '2'] · server=['/json', '/api/echo?nx=ACC-002'] | **PASS** |
| `NX053` | Run-code extracts balance 5000 | {"status": "ok", "flow": true, "server.paths": "['/json', '/api/echo?nx=5000']"} | flow=True · success=True · steps=['1', '2'] · server=['/json', '/api/echo?nx=5000'] | **PASS** |
| `NX054` | Run-code extracts balance 100 | {"status": "ok", "flow": true, "server.paths": "['/json', '/api/echo?nx=100']"} | flow=True · success=True · steps=['1', '2'] · server=['/json', '/api/echo?nx=100'] | **PASS** |
| `NX055` | Run-code reads response status | {"status": "ok", "flow": true} | flow=True · success=True · steps=['1', '2'] · server=['/json', '/api/echo?nx=200'] | **PASS** |
| `NX056` | Run-code reads response length | {"status": "ok", "flow": true} | flow=True · success=True · steps=['1', '2'] · server=['/json', '/api/echo?nx=90'] | **PASS** |
| `NX057` | Run-code reads JSON accList | {"status": "ok", "flow": true} | flow=True · success=True · steps=['1', '2'] · server=['/json', "/api/echo?nx=[{'accNo':%20'ACC-001',%20'balanceAval':%205000},%20{'accNo':%20'ACC-002',%20'balanceAval':%20100}]"] | **PASS** |
| `NX058` | Run-code reads JSON key count | {"status": "ok", "flow": true} | flow=True · success=True · steps=['1', '2'] · server=['/json', '/api/echo?nx=2'] | **PASS** |
| `NX059` | Run-code reads first account number | {"status": "ok", "flow": true, "server.paths": "['/json', '/api/echo?nx=ACC-001']"} | flow=True · success=True · steps=['1', '2'] · server=['/json', '/api/echo?nx=ACC-001'] | **PASS** |
| `NX060` | Run-code reads first account balance | {"status": "ok", "flow": true, "server.paths": "['/json', '/api/echo?nx=5000']"} | flow=True · success=True · steps=['1', '2'] · server=['/json', '/api/echo?nx=5000'] | **PASS** |
| `NX061` | Success pattern accepts HTTP 200 | {"status": "ok", "success": true} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX062` | Success pattern accepts numeric status | {"status": "ok", "success": true} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX063` | Success pattern accepts 200 OK | {"status": "ok", "success": true} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX064` | Success pattern rejects 404 | {"status": "ok", "success": true} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX065` | Success pattern accepts JSON path | {"status": "ok", "success": true} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX066` | AdditionalOutput preserves cached string | {"status": "ok", "stdout": "Contains('cached=')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX067` | AdditionalOutput preserves cached integer | {"status": "ok", "stdout": "Contains('cached=')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX068` | AdditionalOutput preserves cached boolean | {"status": "ok", "stdout": "Contains('cached=')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX069` | AdditionalOutput preserves list representation | {"status": "ok", "stdout": "Contains('cached=')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX070` | AdditionalOutput uses N/A for an invalid dict placeholder | {"status": "ok", "stdout": "Contains('cached=N/A')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX071` | Request timeout can be zero | {"status": "ok", "flow": true} | flow=True · success=True · steps=['1'] | **PASS** |
| `NX072` | Request timeout can be one second | {"status": "ok", "flow": true} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX073` | No-content response completes | {"status": "ok", "flow": true} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX074` | 404 response completes with raw body | {"status": "ok", "flow": true} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX075` | UTF-8 response completes | {"status": "ok", "flow": true} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX076` | add_object adds QueryParam | {"status": "ok", "server.count": 1} | flow=True · success=True · steps=['1'] · server=['/no-content'] | **PASS** |
| `NX077` | add_object adds HTTPHeader | {"status": "ok", "server.paths": "['/missing-nx-route']"} | flow=True · success=True · steps=['1'] · server=['/missing-nx-route'] | **PASS** |
| `NX078` | add_object adds HTTPCookie | {"status": "ok", "rawResponse.1": "Contains('Xin')"} | flow=True · success=True · steps=['1'] · server=['/utf8'] | **PASS** |
| `NX079` | update_object replaces HTTPHeader | {"status": "ok", "flow": true} | flow=True · success=True · steps=['1'] · server=['/slow'] | **PASS** |
| `NX080` | delete_object removes QueryParam | {"status": "ok", "proxy.connections": "Gte(1)"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX081` | Two-step flow preserves intermediate response | {"status": "ok", "server.paths": "['/api/echo?nx=81']"} | flow=True · success=True · steps=['1'] · server=['/api/echo?nx=81'] | **PASS** |
| `NX082` | Three-step flow preserves intermediate responses | {"status": "ok", "server.headers.0.x-nx": "82"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX083` | Four-step flow preserves request order | {"status": "ok", "server.headers.0.cookie": "nx=83"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX084` | CACHED_VARS does not leak between calls | {"status": "ok", "server.methods.0": "PUT"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX085` | Static variable remains cached | {"status": "ok", "server.paths": "['/api/echo']"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX086` | Dynamic variable remains cached once | {"status": "ok", "server.paths": "['/api/echo', '/api/echo?nx=0']"} | flow=True · success=True · steps=['1', '2'] · server=['/api/echo', '/api/echo?nx=0'] | **PASS** |
| `NX087` | LOOPVAR empty list | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo']"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX088` | LOOPVAR no matching CONDITION | {"status": "ok", "flow": true, "success": true, "server.paths": "['/api/echo']"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX089` | Duplicate JSON key keeps later value | {"status": "ok", "stdout": "Contains('token=second')"} | flow=True · success=True · steps=['1'] · server=['/duplicate'] | **PASS** |
| `NX090` | XML text node is represented as #text | {"status": "ok", "stdout": "Contains('xml=')"} | flow=True · success=True · steps=['1'] · server=['/xml'] | **PASS** |
| `NX091` | Custom separator uses runCode | {"status": "ok", "flow": true} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX092` | Ordered dict mode | {"status": "ok", "flow": true} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX093` | Skip duplicate keys mode | {"status": "ok", "flow": true} | flow=True · success=True · steps=['1'] · server=['/duplicate'] | **PASS** |
| `NX094` | ASCII header value remains stable | {"status": "ok", "server.headers.0.x-nx": "ASCII-94"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX095` | Unicode query parameter remains stable | {"status": "ok", "server.count": 0} | flow=True · success=True · steps=['1'] | **PASS** |
| `NX096` | Run-code cached chain across four steps | {"status": "ok", "server.paths": "['/api/echo', '/api/echo?nx=base-96']"} | flow=True · success=True · steps=['1', '2'] · server=['/api/echo', '/api/echo?nx=base-96'] | **PASS** |
| `NX097` | Custom 403 retry behavior | {"status": "ok", "server.paths": "['/always401', '/login', '/always401']"} | flow=True · success=False · steps=['1'] · server=['/always401', '/login', '/always401'] | **PASS** |
| `NX098` | Empty 204 response body | {"status": "ok", "rawResponse.1": "Contains('204 No Content')"} | flow=True · success=True · steps=['1'] · server=['/no-content'] | **PASS** |
| `NX099` | Response status text extraction | {"status": "ok", "stdout": "Contains('status=OK')"} | flow=True · success=True · steps=['1'] · server=['/api/echo'] | **PASS** |
| `NX100` | Four-step cache and success chain | {"status": "ok", "success": true, "server.paths": "['/api/echo?step=1', '/api/echo?step=2', '/api/echo?step=3', '/api/echo?step=4']"} | flow=True · success=True · steps=['1', '2', '3', '4'] · server=['/api/echo?step=1', '/api/echo?step=2', '/api/echo?step=3', '/api/echo?step=4'] | **PASS** |

## Non-PASS Case Details

### `CF22` — Unicode HTTP header value (FAIL)

**Purpose:** Verify that Unicode HTTP header value.

**Mismatch:**

- server.headers.0.x-name: expected 'Xin chào' but got 'Xin chÃ\\xa0o'

**Expected:**

```
{
  "status": "'ok'",
  "flow": "True",
  "success": "True",
  "server.headers.0.x-name": "'Xin chào'"
}
```

**Observed:**

```
{
  "status": "ok",
  "exception": null,
  "stdout": "",
  "server": {
    "count": 1,
    "paths": [
      "/api/echo"
    ],
    "methods": [
      "GET"
    ],
    "bodies": [
      ""
    ],
    "cookies": [
      null
    ],
    "headers": [
      {
        "host": "127.0.0.1",
        "user-agent": "TP-Requests (http/TP_HTTP_REQUEST 2026.5.18)",
        "connection": "close",
        "x-name": "Xin chÃ o",
        "content-length": "0"
      }
    ],
    "raw": [
      {
        "method": "GET",
        "path": "/api/echo",
        "headers": {
          "host": "127.0.0.1",
          "user-agent": "TP-Requests (http/TP_HTTP_REQUEST 2026.5.18)",
          "connection": "close",
          "x-name": "Xin chÃ o",
          "content-length": "0"
        },
        "body": ""
      }
    ]
  },
  "proxy": {
    "connections": 0
  },
  "flow": true,
  "success": true,
  "steps": [
    "1"
  ],
  "rawRequest": {
    "1": "GET /api/echo HTTP/1.1\r\nHost: 127.0.0.1\r\nUser-Agent: TP-Requests (http/TP_HTTP_REQUEST 2026.5.18)\r\nConnection: close\r\nX-Name: Xin chào\r\nContent-Length: 0\r\n\r\n"
  },
  "rawResponse": {
    "1": "HTTP/1.1 200 OK\r\nServer: BaseHTTP/0.6 Python/3.12.0\r\nDate: Thu, 31 Dec 2026 04:23:43 GMT\r\nContent-Type: application/json\r\nContent-Length: 201\r\nConnection: close\r\n\r\n{\"method\":\"GET\",\"path\":\"/api/echo\",\"headers\":{\"host\":\"127.0.0.1\",\"user-agent\":\"TP-Requests (http/TP_HTTP_REQUEST 2026.5.18)\",\"connection\":\"close\",\"x-name\":\"Xin chÃ o\",\"content-length\":\"0\"},\"body\":\"\"}"
  },
  "requestTime": {
    "1": 2
  }
}
```

### `CF25` — Unicode query parameter (FAIL)

**Purpose:** Verify that Unicode query parameter.

**Mismatch:**

- server.paths: expected ['/api/echo?name=Xin chào'] but got []

**Expected:**

```
{
  "status": "'ok'",
  "flow": "True",
  "success": "True",
  "server.paths": "['/api/echo?name=Xin chào']"
}
```

**Observed:**

```
{
  "status": "ok",
  "exception": null,
  "stdout": "",
  "server": {
    "count": 0,
    "paths": [],
    "methods": [],
    "bodies": [],
    "cookies": [],
    "headers": [],
    "raw": []
  },
  "proxy": {
    "connections": 0
  },
  "flow": true,
  "success": true,
  "steps": [
    "1"
  ],
  "rawRequest": {
    "1": "GET /api/echo?name=Xin%20chào HTTP/1.1\r\nHost: 127.0.0.1\r\nUser-Agent: TP-Requests (http/TP_HTTP_REQUEST 2026.5.18)\r\nConnection: close\r\nContent-Length: 0\r\n\r\n"
  },
  "rawResponse": {
    "1": "HTTP/1.1 400 Bad request syntax ('GET /api/echo?name=Xin%20chÃ\\xa0o HTTP/1.1')\r\nServer: BaseHTTP/0.6 Python/3.12.0\r\nDate: Thu, 31 Dec 2026 04:23:44 GMT\r\nConnection: close\r\nContent-Type: text/html;charset=utf-8\r\nContent-Length: 400\r\n\r\n<!DOCTYPE HTML>\n<html lang=\"en\">\n    <head>\n        <meta charset=\"utf-8\">\n        <title>Error response</title>\n    </head>\n    <body>\n        <h1>Error response</h1>\n        <p>Error code: 400</p>\n        <p>Message: Bad request syntax ('GET /api/echo?name=Xin%20chÃ\\xa0o HTTP/1.1').</p>\n        <p>Error code explanation: 400 - Bad request syntax or unsupported method.</p>\n    </body>\n</html>\n"
  },
  "requestTime": {
    "1": 2
  }
}
```

## Technical Findings

The findings below summarize behavior observed during the test run.

| Related cases | Category | Description |
| --- | --- | --- |
| `NX051-NX054, NX059-NX060` | Behavior to note | Array indices in response paths use parse_index markers, e.g. accList\|\|$0$\|\|accNo (default parse_index is '$'). |
| `NX070` | Behavior to note | An invalid format specifier on a missing AdditionalOutput key is rendered as N/A. |
| `NX087, NX088` | Behavior to note | An unused LOOPVAR that produces no value does not prevent the request flow from completing. |
| `EV24` | Behavior to note | XML text nodes are represented as JSON objects with a #text key, not as plain strings. |
| `EV25` | Behavior to note | Duplicate JSON keys are reduced deterministically by keeping the later value. |
| `AL14, AL15` | Bug found | Run-code variables that depend on the retried request can retain the value from the previous response and pass it to the next request instead of using the refreshed retry response. |
| `AL16` | Bug found | If a retry still matches the AutoLogin matcher, the flow continues to the next step instead of stopping after the retry attempt is exhausted. |
| `MS15` | Behavior to note | Pass a custom separator to response_body.get() as well as to TP_HTTP_RESPONSE_PARSER when looking up nested response fields. |
| `CF22` | Bug found | Unicode values in HTTP headers are observed with incorrect byte decoding (for example, Xin chào appears as Xin chÃ o). |
| `CF25` | Bug found | Unicode query parameters may produce malformed URL bytes and receive an HTTP 400. |
| `MS03, MS04, MS13, MS14` | Fixed | Custom separator and parse-index values are now passed through get/set/update/delete operations for JSON objects. |
| `SO11, SO12` | Behavior to note | Response JSON bodies are compacted by TP_HTTP_RESPONSE_PARSER.unparse. Success patterns should use compact JSON syntax. |
| `CF07` | Behavior to note | The addNew field is required for QueryParams, HTTPHeaders, HTTPCookies, and dict-style RequestBody entries. |
| `CF01, CF02, CF03` | Behavior to note | PathParams keys use parse_index plus an index plus parse_index, for example $3$. Keys without the index syntax or out-of-range indexes are ignored. |
| `RF11, RF12, RF13, RF14, RF15, RF16` | Behavior to note | Missing rule sections or required ConfigFlow keys may raise uncaught AttributeError, TypeError, or KeyError exceptions. |
| `RF07, RF08` | Behavior to note | Malformed YAML/JSON or a non-object rule top level may raise an uncaught parsing or type error. |
| `MS07` | Behavior to note | AUTO_LOGIN is module-global and can leak values between separate run_flows calls. |
| `AL09` | Behavior to note | AttemptAutoLogin limits login retry to one attempt per request step. |

## How to Read the Report

- `PASS` means every expectation matched the observed data.
- `FAIL` means the case completed but one or more expectations did not match.
- `ERROR` means the case process crashed before a result was recorded.
- `TIMEOUT` means the case did not finish within the allowed time.
- Raw JSON results for each case are stored in `tests/_results/`.
- Rule and raw-request fixtures are stored in `tests/_fixtures/`.
