"""Independent evidence record for a bounded, already completed execution."""
import hashlib
import json

def receipt(task_id, *, exit_code, stdout, stderr):
    if not isinstance(task_id, str) or not 1 <= len(task_id) <= 128:
        raise ValueError("Invalid task")
    if type(exit_code) is not int or not isinstance(stdout, bytes) or not isinstance(stderr, bytes):
        raise ValueError("Invalid evidence")
    if len(stdout) + len(stderr) > 8_000_000:
        raise ValueError("Evidence exceeds cap")
    digest = lambda data: hashlib.sha256(data).hexdigest()
    return {"task_id":task_id,"exit_code":exit_code,"stdout_sha256":digest(stdout),
            "stderr_sha256":digest(stderr),"status":"exit-zero" if exit_code == 0 else "exit-nonzero",
            "verified_outcome":False}
