"""rm_kapisi testleri: python3 -m unittest hooks/test_rm_kapisi.py"""
import json, os, subprocess, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rm_kapisi import incele

RED = [
    "cd $T/skor; rm -f yeni/*; ls",
    "cd /tmp/x && rm -rf build",
    "pushd out\nrm a.txt\npopd",
    "( cd x && rm -f y )",
    'rm -f $O/*',
    'rm -rf "$DIR"/cache',
    'sudo rm -rf $X',
    'cd /a && FOO=1 rm b',
]
SERBEST = [
    "rm -f /tmp/a.txt",
    "rm -rf ~/x/y",
    'rm -f "${O:?}"/*',
    'rm -f "$HOME/.cache/x"',
    "cd /a && rm -f /a/b",
    "cd repo && git rm --cached x.mp4",
    "ssh air 'cd ~/x && rm -f y/*'",
    "cd /a && cat > f.sh <<'EOF'\nrm -f yeni/*\nEOF\nbash f.sh",
    'cd /a && echo "rm -f b"',
    "cd /a && git status",
    "rm -- /tmp/-garip",
    "cd /a; ls | grep rm",
]

class T(unittest.TestCase):
    def test_red(self):
        for k in RED:
            self.assertIsNotNone(incele(k), k)
    def test_serbest(self):
        for k in SERBEST:
            self.assertIsNone(incele(k), k)
    def test_kanca_cikis_kodu(self):
        yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rm_kapisi.py")
        def kos(c):
            return subprocess.run([sys.executable, yol], input=json.dumps({"tool_name": "Bash", "tool_input": {"command": c}}), capture_output=True, text=True)
        r = kos("cd x; rm -f y/*")
        self.assertEqual(r.returncode, 2); self.assertIn("rm kapisi", r.stderr)
        self.assertEqual(kos("ls -la").returncode, 0)

if __name__ == "__main__":
    unittest.main()
