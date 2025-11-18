import os
from gitingest import ingest

class CodebaseReader:
    def __init__(self, repo_url, local_path):
        self.repo_url = repo_url
        self.local_path = local_path

    def clone_and_ingest(self):
        # Clone and ingest the repo using gitingest
        return ingest(self.repo_url, output=self.local_path)
