import requests
from redash.query_runner import BaseQueryRunner, register
from redash.utils import json_dumps

class CustomRest(BaseQueryRunner):
    @classmethod
    def name(cls):
        return "Custom REST Connector"

    @classmethod
    def configuration_schema(cls):
        return {
            "type": "object",
            "properties": {
                "base_url": {"type": "string", "title": "API Base URL"},
            },
            "required": ["base_url"]
        }

    noop_query = ""

    def run_query(self, query, user):
        url = self.configuration.get("base_url")
        try:
            response = requests.get(url, timeout=15)
            response.raise_for_status()
            data = response.json()

            # --- Normalize data ---
            rows = []
            if isinstance(data, list):
                for item in data:
                    if isinstance(item, dict):
                        rows.append(item)
                    else:
                        rows.append({"value": item})
            elif isinstance(data, dict):
                rows = [data]
            else:
                rows = [{"value": data}]

            # Collect all possible keys to ensure uniform columns
            all_keys = set()
            for row in rows:
                all_keys.update(row.keys())

            # Create columns schema
            columns = [{"name": key, "type": "string"} for key in all_keys]

            # Fill missing keys with None
            normalized_rows = [
                {key: row.get(key, None) for key in all_keys} for row in rows
            ]

            return json_dumps({"columns": columns, "rows": normalized_rows}), None

        except Exception as e:
            return None, f"Error: {str(e)}"

register(CustomRest)
