from lintly.patch import Patch


def test_changed_lines_for_single_line_new_file():
    diff = r"""diff --git a/example.py b/example.py
new file mode 100644
index 0000000..939757f
--- /dev/null
+++ b/example.py
@@ -0,0 +1 @@
+import os
\ No newline at end of file
"""

    assert Patch(diff).changed_lines == [{
        'file_name': 'example.py',
        'content': '+import os',
        'line_number': 1,
        'position': 1,
    }]
