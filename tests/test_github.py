from lintly.backends import github
from lintly.patch import Patch
from lintly.projects import Project


def test_diff_with_non_utf8_content(monkeypatch):
    diff = (b'+++ b/config.ini\n@@ -1,1 +1,1 @@\n-old\n+\x90\n'
            b'+++ b/app.py\n@@ -1,1 +1,1 @@\n-old\n+new\n')
    monkeypatch.setattr(github.GitHubAPIClient, 'get', lambda *args, **kwargs: diff)
    project = Project('owner/repo')
    backend = github.GitHubBackend('token', project, 'test')

    patch = Patch(backend.get_pr_diff(1))
    assert patch.get_patch_position('app.py', 1) == 2
