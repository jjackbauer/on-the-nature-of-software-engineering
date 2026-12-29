#!/usr/bin/env python3
"""Example trusted adapter for a configured OpenAI-compatible chat-completions endpoint.
Not a sandbox; do not point at an untrusted endpoint or send confidential tasks.
No network requests are made unless invoked with explicit configuration.
"""
import json, os, sys, urllib.request

def main():
    packet=json.load(sys.stdin)
    url=os.environ['FACTORY_CHAT_COMPLETIONS_URL']
    if not url.startswith('https://') and not url.startswith(('http://localhost:', 'http://127.0.0.1:')):
        raise ValueError('HTTPS or explicit loopback endpoint required')
    body={'model':os.environ['FACTORY_MODEL'],'messages':[{'role':'system','content':'Solve the supplied domain task using the proposal schema and restrictions in its contract. Return only the requested JSON object. Do not emit Markdown.'},{'role':'user','content':json.dumps(packet)}], 'max_tokens':packet['max_output_tokens']}
    headers={'Content-Type':'application/json'}
    if os.environ.get('FACTORY_API_KEY'):headers['Authorization']='Bearer '+os.environ['FACTORY_API_KEY']
    with urllib.request.urlopen(urllib.request.Request(url,data=json.dumps(body).encode(),headers=headers),timeout=100) as r:
        data=json.load(r)
    message=data['choices'][0]['message']['content']
    try: proposal=json.loads(message)
    except (ValueError,TypeError): proposal=None
    print(json.dumps({'proposal':proposal,'usage':{'provider_usage':data.get('usage'),'model':data.get('model'),'response_id':data.get('id'),'finish_reason':data['choices'][0].get('finish_reason')},'raw_model_output':message}))
if __name__=='__main__':main()
