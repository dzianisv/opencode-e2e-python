import subprocess

def test_hello(capsys):
    result = subprocess.run(["python3", "hello.py"], capture_output=True, text=True)
    assert result.stdout.strip() == "Hello, World!"
    assert result.returncode == 0