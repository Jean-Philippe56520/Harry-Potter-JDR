"""Concrete GitHub REST transport for the existing transaction callbacks."""
import base64
import json
import re
from urllib.request import Request, urlopen
from urllib.parse import quote

class GitHubTransport:
    def __init__(self, repository, branch, token, *, opener=urlopen):
        if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
            raise ValueError("Invalid repository")
        if not branch or not token:
            raise ValueError("Branch and token required")
        self.base = "https://api.github.com/repos/" + repository
        self.branch = quote(branch, safe="")
        self.token = token
        self.opener = opener

    def _call(self, method, path, data=None):
        req = Request(self.base + path, method=method,
                      headers={"Authorization": "Bearer " + self.token,
                               "Accept": "application/vnd.github+json",
                               "Content-Type": "application/json"},
                      data=None if data is None else json.dumps(data).encode())
        with self.opener(req, timeout=30) as response:
            return json.load(response)

    def head(self):
        return self._call("GET", "/git/ref/heads/" + self.branch)["object"]["sha"]

    def read(self, sha, path):
        data = self._call("GET", "/contents/" + quote(path, safe="/") + "?ref=" + sha)
        if data["encoding"] != "base64":
            raise ValueError("Unsupported file encoding")
        return base64.b64decode(data["content"]).decode("utf-8")

    def tree(self, parent, entries):
        base = self._call("GET", "/git/commits/" + parent)["tree"]["sha"]
        return self._call("POST", "/git/trees", {"base_tree":base,"tree":entries})["sha"]

    def commit(self, tree, parent, message):
        return self._call("POST", "/git/commits", {"tree":tree,"parents":[parent],"message":message})["sha"]

    def move(self, sha, expected):
        if self.head() != expected:
            return False
        parents = self._call("GET", "/git/commits/" + sha)["parents"]
        if [p["sha"] for p in parents] != [expected]:
            return False
        result = self._call("PATCH", "/git/refs/heads/" + self.branch,
                            {"sha":sha,"force":False})
        return result["object"]["sha"] == sha

    def callbacks(self):
        return {name:getattr(self,name) for name in ("head","read","tree","commit","move")}
