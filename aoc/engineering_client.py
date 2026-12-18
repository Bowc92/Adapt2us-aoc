"""Operator-local AOC client for the Engineering runner v1 contract."""
import hashlib
import http.client
import json
import re

class EngineeringClient:
    def __init__(self, key):
        if not isinstance(key,str) or not re.fullmatch(r'[A-Za-z0-9_-]{32,128}',key):
            raise ValueError('Operator key required')
        self.key=key
    def _call(self, method, path, body=None):
        c=http.client.HTTPConnection('127.0.0.1',8766,timeout=15)
        try:
            c.request(method,path,json.dumps(body) if body is not None else None,{'Authorization':'Bearer '+self.key,'Content-Type':'application/json'})
            r=c.getresponse();raw=r.read(131073)
            if r.status not in (200,201) or len(raw)>131072:
                raise RuntimeError('Engineering request failed; no automatic retry')
            return json.loads(raw)
        finally: c.close()
    def submit(self, request):
        return self._call('POST','/v1/jobs',request)
    def status(self, job, evaluation=False):
        if not isinstance(job,str) or not re.fullmatch(r'[a-f0-9]{32}',job):
            raise ValueError('Invalid job ID')
        return self._call('GET','/v1/jobs/'+job+('/evaluation' if evaluation else ''))
    def health(self):
        return self._call('GET','/v1/health')
    def record_observation(self, operations, scope, task, job):
        # Caller must independently authorize this AOC task and local operator.
        state=self.status(job)
        observation={'job':job,'state':state['state']}
        if state['state']=='review_required':
            observation['evaluation']=self.status(job,True)
        payload=json.dumps(observation,sort_keys=True,separators=(',',':'))
        operations.record(scope,task,hashlib.sha256(payload.encode()).hexdigest(),'observation',payload)
        return observation
