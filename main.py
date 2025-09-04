#!/usr/bin/env python3
import sys, json, time, random
from pathlib import Path

author = 't.me/Bengamin_Button t.me/XillenAdapter'

events = ['process_create','file_write','net_connect','dns_query','registry_set']

samples = {
	'process_create': lambda: {
		'image': random.choice(['cmd.exe','powershell.exe','python.exe','chrome.exe']),
		'pid': random.randint(100,5000),
		'cmdline': 'echo test',
	},
	'file_write': lambda: {
		'path': random.choice(['C:/temp/a.txt','C:/Windows/Temp/b.log','C:/Users/user/appdata/x.dll']),
		'bytes': random.randint(10, 2048),
	},
	'net_connect': lambda: {
		'dst_ip': f"192.168.1.{random.randint(1,254)}",
		'dst_port': random.choice([80,443,53,22]),
		'proto': random.choice(['tcp','udp'])
	},
	'dns_query': lambda: {
		'query': random.choice(['example.com','api.service.local','microsoft.com'])
	},
	'registry_set': lambda: {
		'key': 'HKCU\\Software\\Test', 'value': 'Enabled', 'type': 'REG_SZ'
	}
}

def gen_event():
	kind = random.choice(events)
	payload = samples[kind]()
	return {'ts': int(time.time()), 'type': kind, 'data': payload, 'authors': author}


def main():
	print(author)
	count = 100
	out = None
	for i in range(1, len(sys.argv)):
		if sys.argv[i] == '--count' and i+1 < len(sys.argv):
			count = int(sys.argv[i+1]);
		elif sys.argv[i] == '--out' and i+1 < len(sys.argv):
			out = sys.argv[i+1]
	
	lines = [json.dumps(gen_event(), ensure_ascii=False) for _ in range(count)]
	if out:
		Path(out).write_text('\n'.join(lines), encoding='utf-8')
		print(out)
	else:
		print('\n'.join(lines))

if __name__ == '__main__':
	main()
