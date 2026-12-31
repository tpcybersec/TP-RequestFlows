<div align="center">
	<img src="https://raw.githubusercontent.com/TPCyberSec/TP-RequestFlows/refs/heads/main/assets/TP-RequestFlows.png" height=200>
	<h1>TP-RequestFlows - PyPI</h1>
	<i>A Python library for sending raw HTTP requests in predefined sequences configured via a flow rule. It supports automatic re-login when a session token expires.</i>
	<br><br>
	<a href="https://github.com/TPCyberSec/TP-RequestFlows/releases/"><img src="https://img.shields.io/github/release/TPCyberSec/TP-RequestFlows" height=30></a>
	<a href="#"><img src="https://img.shields.io/github/downloads/TPCyberSec/TP-RequestFlows/total" height=30></a>
	<a href="#"><img src="https://img.shields.io/github/stars/TPCyberSec/TP-RequestFlows" height=30></a>
	<a href="#"><img src="https://img.shields.io/github/forks/TPCyberSec/TP-RequestFlows" height=30></a>
	<a href="https://github.com/TPCyberSec/TP-RequestFlows/issues?q=is%3Aopen+is%3Aissue"><img src="https://img.shields.io/github/issues/TPCyberSec/TP-RequestFlows" height=30></a>
	<a href="https://github.com/TPCyberSec/TP-RequestFlows/issues?q=is%3Aissue+is%3Aclosed"><img src="https://img.shields.io/github/issues-closed/TPCyberSec/TP-RequestFlows" height=30></a>
	<br>
	<a href="#"><img src="https://img.shields.io/pypi/v/TP-RequestFlows" height=30></a>
	<a href="#"><img src="https://img.shields.io/pypi/pyversions/TP-RequestFlows" height=30></a>
	<a href="#"><img src="https://img.shields.io/pypi/dm/TP-RequestFlows" height=30></a>
</div>

---
## Installation
#### From PyPI
```console
pip install TP-RequestFlows
```

#### From Source
```console
git clone https://github.com/TPCyberSec/TP-RequestFlows.git --branch <Branch/Tag>
cd TP-RequestFlows
python -m build
python -m pip install dist/tp_requestflows-<version>-py3-none-any.whl
```

---
## Quick Start

### `run_flows(...)`

```python
import TP_RequestFlows

flow_rules = "/path/to/flow-rules.yaml"
user_profiles = "/path/to/user-profiles.yaml"

run_result = TP_RequestFlows.run_flows(
    flow_rules,
    user_profiles,
    add_object={},
    update_object={},
    delete_object={},
    update_object_mode="replace",
    ReqTimeout=60,
    ReqDelaytime=0,
    sleeptime=20,
    separator="||",
    parse_index="$",
    dupSign_start="{{{",
    dupSign_end="}}}",
    ordered_dict=False,
    skipDuplicated=True,
    update_content_length=True,
    proxy_server=None,
    verbose=True,
)
```

`flow_rules` can be passed as a `dict`, `OrderedDict`, `JSON_DUPLICATE_KEYS`, or a path to an existing YAML flow rule file.

`user_profiles` is an optional argument. It can be a `dict`, `OrderedDict`, or a path to a YAML file containing profiles for multiple users. Its top-level keys are usernames; each username contains the values needed for that profile:

```yaml
flow-check-user:
  role: tester
  password: profile-password
second-user:
  role: reviewer
  password: second-password
```

The flow rule can select the active username with `CACHED_VARS['username']` and access that user's profile through `USER_PROFILES`:

```yaml
environments:
  vars:
    username:
      value: flow-check-user
      runCode: false
    profile_role:
      value: "USER_PROFILES[CACHED_VARS['username']]['role']"
      runCode: true
    profile_password:
      value: "USER_PROFILES[CACHED_VARS['username']]['password']"
      runCode: true
```

Declare `username` before variables that reference `CACHED_VARS['username']`. If `USER_PROFILES` is omitted or `None`, it defaults to an empty dictionary. Directly passed profile objects, YAML profile files, and profile values used in dynamic expressions are supported.

The return value is a dictionary:

```python
{
    "flow": True,
    "success": True,
    "data": {
        "1": {
            "rawRequest": "...",
            "rawResponse": "...",
            "RequestTime": 123,
        }
    }
}
```

- `flow`: Whether the request sequence reached its end; it is `false` if execution stopped early.
- `success`: Whether execution succeeded and the optional success pattern matched. If the final pattern does not match, the sequence still reached its end, so the result is `flow: true` and `success: false`.
- `data`: Responses for completed request steps, keyed by request number. `RequestTime` is reported in milliseconds.

## Flow Rule file format

The implementation uses this top-level structure:

```yaml
environments:
  libs: []
  vars:
    account_number:
      value: "123456789"
      runCode: false
    balance_before:
      value: "1000.00"
      runCode: false
    balance_after:
      value: "850.00"
      runCode: false

RequestFlow:
  "1": /path/to/flows/raw-1.REQ
  "2": /path/to/flows/raw-2.REQ

ConfigFlow:
  "1":
    Host: example.com
    Port: 443
    Scheme: https
    Coding: utf-8
    DelayTime: 5
    WaitForUserInput: []
    PathParams: {}
    QueryParams: {}
    HTTPHeaders: {}
    HTTPCookies: {}
    RequestBody: {}
  "2":
    Host: example.com
    Port: 443
    Scheme: https
    Coding: utf-8

AutoLogin:
  ObtainSessionToken_FlowRules: /path/to/login/rules.yaml
  Matcher:
    CONDITION: OR
    PATTERN:
      - 'HTTP/(1\.1|2) 401'
      - "Location: /login"
  Extractors:
    session: "TP_HTTP_RESPONSE_PARSER(Flows_AutoLogin['2']['rawResponse']).response_cookies.get('session')['value']"

PATTERN_SuccessFlow: "Welcome, admin"
AdditionalOutput:
  - "Account: {account_number}"
  - "Balance before: {balance_before}"
  - "Balance after: {balance_after}"
```

### `environments`

Variables are available to `{varName}` placeholders in formatted flow values. Double braces (`{{` and `}}`) to include literal braces.

```yaml
environments:
  libs:
    - "import re"
    - "from urllib.parse import quote"
  vars:
    static_user:
      value: admin
      runCode: false
    csrf_token:
      value: "re.search(r'name=\"csrf\" value=\"([^\"]+)\"', Flows['1']['rawResponse']).group(1)"
      runCode: true
```

Dynamic expressions (`runCode: true`) are evaluated as Python expressions. They can access `Flows`, a mapping of completed steps to their raw request/response data, and `USER_INPUT`, a mapping of answers collected by `WaitForUserInput`. `libs` entries are executed as Python import statements.

A `runCode: true` variable can reuse a previously evaluated variable from `environments.vars` through the `CACHED_VARS` dictionary, which holds values cached during the current `run_flows` call. Declare the referenced variable first:

```yaml
vars:
  base_path:
    value: /api/users
    runCode: false
  active_users_path:
    value: "CACHED_VARS['base_path'] + '?active=true'"
    runCode: true
```

Here, `active_users_path` evaluates to `/api/users?active=true`. Use `CACHED_VARS['variable_name']` inside the Python expression; a bare `variable_name` is not automatically defined in the expression's namespace.

A variable can also iterate over a list:

```yaml
accNo:
  LOOPVAR: "TP_HTTP_RESPONSE_PARSER(Flows['1']['rawResponse']).response_body.get('data||accList')['value']"
  CONDITION: "int(LOOPDATA['balanceAval']) > 1000"
  value: "LOOPDATA['accNo']"
  runCode: true
```

> Rule files are executable configuration: only load trusted files.

### `RequestFlow`

Maps request numbers to raw HTTP request files:

```yaml
RequestFlow:
  "1": /path/to/flows/raw-1.REQ
  "2": /path/to/flows/raw-2.REQ
```

Use paths for raw-request files. The request number must be a string and must match the corresponding key in `ConfigFlow`.

### `ConfigFlow`

`ConfigFlow.<requestNumber>` contains connection settings and optional request transformations.

| Field | Description |
| --- | --- |
| `Host` | Target hostname. Required for sending. |
| `Port` | Target port. Required for sending. |
| `Scheme` | `http` or `https`. Required for sending. |
| `Coding` | File and response character encoding; defaults to `utf-8`. |
| `DelayTime` | Optional delay before the next step, overriding `ReqDelaytime`. |
| `WaitForUserInput` | Optional list of prompts; see below. |
| `PathParams` | Existing path parameter values to replace. |
| `QueryParams` | Query parameters to replace or add. |
| `HTTPHeaders` | HTTP headers to replace or add. |
| `HTTPCookies` | Cookies to replace or add. |
| `RequestBody` | A `dict`/`OrderedDict` to replace or add individual body fields; any other value replaces the complete body. Bytes are decoded, and other values are converted to strings. |

Each parameter entry uses `value`. Include `addNew` for entries in `QueryParams`, `HTTPHeaders`, `HTTPCookies`, and dictionary-style `RequestBody`; it controls whether a missing key can be created. `PathParams` only replaces existing path parameters.

```yaml
QueryParams:
  page:
    value: "{page_number}"
    addNew: false
```

Set `addNew` to `true` when the key should be allowed to be created even if it is not present in the raw request.
The `{page_number}` placeholder in this example must be declared as a variable under `environments.vars`.

For a complete body, any `RequestBody` value other than a `dict` or `OrderedDict` takes the full-body path. A bytes value is decoded; any other value is converted with `str()`. Both `{varName}` environment placeholders and `{AUTO_LOGIN||name}` tokens are substituted before the request is sent. For example, this YAML rule string uses the `session` value extracted into `AUTO_LOGIN` and the `username` environment variable:

```yaml
RequestBody: '{{"username":"{username}","session":"{AUTO_LOGIN||session}","amount":100}}'
```

The doubled outer braces preserve the literal JSON object braces during Python string formatting. After substitution, the body resembles `{"username":"alice","session":"<extracted value>","amount":100}`. A complete body replaces the entire existing body and does not use per-field `addNew` settings. Other Python values are stringified, not automatically JSON-serialized; provide a string or bytes value for structured JSON bodies. The current implementation reliably recognizes one `{AUTO_LOGIN||name}` token in a complete body value. Use a body format that matches the request's `Content-Type`.

For this example, define `username` in `environments.vars` and ensure the `session` extractor has populated `AUTO_LOGIN` before this request runs.

### Automatic re-login

`AutoLogin` uses the following keys in the rule file:

```yaml
AutoLogin:
  ObtainSessionToken_FlowRules: /path/to/login/rules.yaml
  Matcher:
    CONDITION: OR
    PATTERN:
      - 'HTTP/(1\.1|2) 401'
      - "Location: /login"
  Extractors:
    session: "TP_HTTP_RESPONSE_PARSER(Flows_AutoLogin['2']['rawResponse']).response_cookies.get('session')['value']"
```

Field guide:

- `ObtainSessionToken_FlowRules`: Path to the rules file that performs the login. It is passed to `run_flows` when re-login is needed. The login is accepted only if both `flow` and `success` in the result are `true`.
- `Matcher`: Specifies which response should trigger re-login.
  - `CONDITION`: Combines the entries in `PATTERN`. Use `AND` when every pattern must match, or `OR` when any one match is enough.
  - `PATTERN`: List of strings or regular expressions checked against the response. In this example, a `401` status line or a `Location: /login` header triggers re-login because `CONDITION` is `OR`. In YAML single-quoted regex strings, backslashes are preserved literally.
- `Extractors`: Maps variable names to expressions that read values from the login flow results. Here, `session` is the output name, and its expression reads the `value` of the `session` cookie from `Flows_AutoLogin['2']['rawResponse']`. Change the flow step, cookie name, and expression to match your login rules and response.

Each extracted value is stored globally in `AUTO_LOGIN` under its extractor name. Reference it in request values with `{AUTO_LOGIN||<name>}`, for example `{AUTO_LOGIN||session}` for the example above. The same placeholder can be used in a complete-body `RequestBody` of any type other than `dict` or `OrderedDict`; bytes are decoded and other values are converted to strings before substitution.

Matcher conditions:

- `AND`: Every pattern must match.
- `OR`: At least one pattern must match.

### Success check

`PATTERN_SuccessFlow` is a regular expression matched against the final raw response:

```yaml
PATTERN_SuccessFlow: "Welcome, admin"
```

### `AdditionalOutput`

Use `AdditionalOutput` to print extra information after the request loop exits, such as an account number and balances before and after a transaction. `AdditionalOutput` must be a list containing only strings. Each string is formatted with values cached from `environments.vars` and printed on its own line. It is printed before `run_flows` returns, including when a handled failure stopped the loop.

Placeholders that do not match an available cached variable are rendered as `N/A`. Use double braces (`{{` and `}}`) for literal braces:

When `AdditionalOutput` is not a list containing only strings, no additional output is printed.

```yaml
AdditionalOutput:
  - "Account: {account_number}"
  - "Balance before: {balance_before}"
  - "Balance after: {balance_after}"
  - "Literal braces: {{example}}"
```

Define the referenced names in `environments.vars`. Variables can be static values or dynamic expressions that read the flow responses:

```yaml
vars:
  account_number:
    value: "123456789"
    runCode: false
  balance_before:
    value: EXPRESSION_TO_READ_BALANCE_BEFORE_FROM_FLOWS
    runCode: true
  balance_after:
    value: EXPRESSION_TO_READ_BALANCE_AFTER_FROM_FLOWS
    runCode: true
```

Replace the example expressions with Python expressions appropriate for the response format and request numbers in your flow. Names inside braces must match the variable names in `environments.vars`.

## Runtime request changes

### `add_object`

Adds or sets values per request number:

```python
add_object = {
    "1": {
        "QueryParams": {"debug": "true"},
        "HTTPHeaders": {"X-Custom-Header": "InjectedValue"},
        "HTTPCookies": {"session": "abc123"},
        "RequestBody": {"extraField": "value"},
    }
}
```

### `update_object`

Updates existing request properties per request number:

```python
update_object = {
    "2": {
        "RequestMethod": "PUT",
        "RequestFragment": "details",
        "HTTPVersion": "HTTP/1.1",
        "PathParams": {"userId": "42"},
        "QueryParams": {"sort": "desc"},
        "HTTPHeaders": {"User-Agent": "MyCustomAgent/1.0"},
        "HTTPCookies": {"session": "new-session"},
        "RequestBody": {"name": "Updated name"},
    }
}
```

`update_object_mode` accepts:

- `replace`: replace the current value.
- `append`: append text to the current value.
- `prepend`: prepend text to the current value.

### `delete_object`

Removes keys from request components:

```python
delete_object = {
    "1": {
        "QueryParams": ["debug"],
        "HTTPHeaders": ["X-Debug"],
        "HTTPCookies": ["tracking_id"],
        "RequestBody": ["temporary"],
    }
}
```

## Timing and proxy options

```python
result = TP_RequestFlows.run_flows(
    "/path/to/flow-rules.yaml",
    ReqTimeout=30,
    ReqDelaytime=1,
    sleeptime=20,
    update_content_length=True,
    proxy_server={"type": "http", "host": "127.0.0.1", "port": 8080},
)
```

- `ReqTimeout`: Timeout passed to each HTTP request.
- `ReqDelaytime`: Delay after each request step.
- `DelayTime` in `ConfigFlow.<requestNumber>` overrides `ReqDelaytime` for that step.
- `sleeptime`: Response time threshold for red highlighting in verbose output, in seconds.
- `proxy_server`: Proxy configuration with `type`, `host`, and `port` keys.
- `update_content_length`: Recalculates `Content-Length` after request changes.

## User prompts

Add `WaitForUserInput` to `ConfigFlow.<requestNumber>` to pause before that request step:

```yaml
WaitForUserInput:
  - enabled: true
    message: "Continue? "
    variableName: approval
```

When `variableName` is provided, `input()` stores the answer in `USER_INPUT[variableName]`.
Dynamic environment expressions can read that answer using the same key:

```yaml
vars:
  approval:
    value: "USER_INPUT['approval']"
    runCode: true
```

## TP-RequestFlows Tutorial
[![TP-RequestFlows Tutorial](https://img.youtube.com/vi/n6ioRQxgTY4/0.jpg)](https://www.youtube.com/watch?v=n6ioRQxgTY4)

## Contributors
<p align="left">
	<a href="https://github.com/h4x0rl33tx"><img src="https://avatars.githubusercontent.com/u/138019816" width="50" height="50" alt="h4x0rl33tx" style="max-width: 100%"></a>
</p>

---
## CHANGELOG
#### [TP-RequestFlows v2026.12.31](https://github.com/TPCyberSec/TP-RequestFlows/tree/2026.12.31)
- **Fixed**: Dynamic variable expressions in `environments` can now access values collected by `WaitForUserInput` from `USER_INPUT`.
- **Fixed**: Flow rule files containing UTF-8 characters are now loaded correctly.
- **Added**: `AdditionalOutput` to print formatted flow variables, such as account details and balances, after a flow run.
- **Fixed**: AutoLogin now retries the request that triggered re-authentication once and does not enter a continuous re-login loop.
- **Updated**: Flow rule files now use YAML (`.yaml`/`.yml`) instead of JSON.
- **Added**: `USER_PROFILES` support for storing and selecting profile information for multiple usernames. It accepts a `dict`, `OrderedDict`, or YAML profile file and can be referenced in flow expressions with `USER_PROFILES`.

#### [TP-RequestFlows v2026.12.12](https://github.com/TPCyberSec/TP-RequestFlows/tree/2026.12.12)
- **Added**: Support per-request delays via the `DelayTime` field in each request's `ConfigFlow`, overriding the global `ReqDelaytime` setting in `run_flows`.
- **Added**: Support for the `WaitForUserInput` field in `ConfigFlow` to pause execution and prompt the user during flow runs.

#### [TP-RequestFlows v2026.5.18](https://github.com/TPCyberSec/TP-RequestFlows/tree/2026.5.18)
- **Updated**: The structure of the AUTOLOGIN value
- **Added**: update_object_mode `replace` (replace the current value with a new value), `append` (add the new value to the end of the current value), `prepend` (add the new value to the beginning of the current value)

#### [TP-RequestFlows v2025.7.1](https://github.com/TPCyberSec/TP-RequestFlows/tree/2025.7.1)
- **Fixed**: Improve and fix some issues

#### [TP-RequestFlows v2025.5.18](https://github.com/TPCyberSec/TP-RequestFlows/tree/2025.5.18)
- **Added**: Support for dynamic variable declaration in `vars` using list iteration with conditions (`LOOPVAR`, `CONDITION`, `value`, `LOOPDATA`, `runCode`).
- **Fixed**: Several encoding issues when sending or processing request data.

#### [TP-RequestFlows v2025.4.30](https://github.com/TPCyberSec/TP-RequestFlows/tree/2025.4.30)
- **Raw Request Flow Execution** via `rules.json` and `raw-*.req` files.
- **Dynamic Variable Injection** using `{varName}` syntax in requests.
- **Python Expression Support** in variable definitions (`runCode: true`) with access to previous flows (`Flows`) and imported libs.
- **AutoLogin Mechanism**:
  - Detects session expiration using regex matchers.
  - Re-authenticates via a predefined login flow.
  - Injects new session values using `AUTO_LOGIN||<varName>` syntax.
- **Regex-Based Success Detection** using `PATTERN_SuccessFlows`.
- **Request Modification at Runtime**:
  - `add_object`: Inject new headers, params, cookies, or body fields.
  - `update_object`: Modify existing request components (method, headers, etc.).
  - `delete_object`: Strip specific fields from requests.
- **Proxy Support**: Optional proxy routing per request.
- **Automatic Content-Length Update** when body is modified.
- **Verbose Mode** for detailed runtime logging and debugging.
- **Custom Request Timing**:
  - `ReqTimeout`: Set request timeout.
  - `ReqDelaytime`: Delay between requests.
  - `sleeptime`: Highlight slow responses.
- **Duplicate JSON Keys** parsing via `json-duplicate-keys` module.

---