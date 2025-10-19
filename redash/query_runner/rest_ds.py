# redash/query_runner/rest_ds.py

import requests
from redash.query_runner import BaseQueryRunner, register
from redash.utils import json_dumps


class RESTDataSource(BaseQueryRunner):
    noop_query = "GET /"

    @classmethod
    def configuration_schema(cls):
        return {
            "type": "object",
            "properties": {
                "base_url": {"type": "string", "title": "Base URL"},
                "auth_token": {"type": "string", "title": "Auth Token", "default": ""},
            },
            "required": ["base_url"],
        }

    def run_query(self, query, user):
        # Example query: "GET /posts/1" or "POST /users {\"name\":\"supraja\"}"
        try:
            parts = query.split(" ", 2)
            method = parts[0].upper()
            endpoint = parts[1]

            url = self.configuration["base_url"].rstrip("/") + endpoint

            headers = {}
            if self.configuration.get("auth_token"):
                headers["Authorization"] = f"Bearer {self.configuration['auth_token']}"

            if method == "GET":
                resp = requests.get(url, headers=headers)
            elif method == "POST":
                body = parts[2] if len(parts) > 2 else "{}"
                resp = requests.post(url, headers=headers, json=json.loads(body))
            else:
                return None, f"Unsupported method {method}"

            resp.raise_for_status()
            data = resp.json()

            # Convert JSON to Redash table format
            if isinstance(data, dict):
                rows = [data]
            else:
                rows = data

            columns = [{"name": k, "type": "string"} for k in rows[0].keys()]
            return json_dumps({"columns": columns, "rows": rows}), None

        except Exception as e:
            return None, str(e)


register(RESTDataSource)
