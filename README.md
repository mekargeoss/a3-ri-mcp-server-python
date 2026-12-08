# Mekarge MCP Server RI

This is a reference implementation of a Python MCP Server using Mekarge A3 as Identity Provider. 

The main idea behind reference implementations are to use widely adopted libraries instead of private libraries, thereby demonstrating the ease of adoption of Mekarge A3. Major dependencies are:

| Dependency                    | Library       |
| ----------------------------- | ------------- |
| FastMCP                       | `fastmcp`     |

## Intended Use

This project is provided as a reference implementation for educational and demonstration purposes. It is not intended to be a production-ready implementation.

This project is licensed independently of Mekarge A3 under the MIT License. See the LICENSE file for details.

## Requirements

* Python 3.x

## Installation

```bash
python -m venv .venv
```

Activate (macOS / Linux):

```bash
source .venv/bin/activate
```

Activate (Windows):

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Mekarge A3 Configuration

Ensure that the `Client` created in Mekarge A3 has:
* `Client Authentication Type` set as `Post (Http Body)`
* `PKCE` feature enabled
* `OpenID` feature enabled

### Application Configuration

Edit `.env` file to update following environment variables:

| Variable                      | Description   |
| ----------------------------- | ------------- |
| `ISSUER_PATH`                 | Issuer Path given for the target Environment |
| `CLIENT_ID`                   | Client Id |
| `CLIENT_SECRET`               | Client Secret |

### Running Server

```bash
python -m app.main
```

## Development

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

Formatting:

```bash
ruff format .
```

Linter:

```bash
ruff check .
```

Type Checker:

```bash
mypy .
```

### License

MIT

