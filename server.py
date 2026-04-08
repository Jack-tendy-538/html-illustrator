import threading
import queue,uuid,os
from wsgiref.simple_server import make_server, WSGIRequestHandler
from bottle import ServerAdapter
from bottle import Bottle, request, response, HTTPError, HTTPResponse, static_file

class Server:
    def __init__(self, core,ip='192.168.0.0',port=8080):
        self.core = core
        self.bottle = Bottle(ip=ip,port=port)
        self.bottle.config['SERVER'] = self
        @self.bottle.get('/api')
        def api(**kwargs):
            cookies = request.get_cookie()
            headers = request.get_header()
            query = request.query()
            self.deal_with_api(query=query,cookies=cookies,headers=headers,**kwargs)

        @self.bottle.get('/page')
        def page(**kwargs):
            cookies = request.get_cookie()
            headers = request.get_header()
            query = request.query()
            self.give_page(query=query,cookies=cookies,headers=headers,**kwargs)

        self.thread = threading.Thread(target=self.bottle.run)
        self.thread.daemon = True
        # self.operations = {} 我们的operations已经重构到Session中了

    def deal_with_api(self,**kwargs):
        session_id = request.query.get('session')
        if session_id not in self.core.sessions:
            raise HTTPError(403,'Session Not Found')
        session = self.core.sessions[session_id]

        # 这里我们直接调用session的deal_with_api方法，传入所有参数
        return session.deal_with_api(**kwargs)

    def give_page(self,**kwargs):
        pass

    def start(self):
        self.thread.start()

class Session:
    def __init__(self, session_id=None):
        self.session_id = session_id or str(uuid.uuid4())
        self.operations = {}

    def deal_with_api(self, **kwargs):
        conum = kwargs.get('conum')
        if conum not in self.operations:
            raise HTTPError(403,'Operation Not Found')
        operation = self.operations[conum]
        return operation.execute(**kwargs)
    
    def add_operation(self, conum, operation):
        self.operations[conum] = operation

    def remove_operation(self, conum):
        if conum in self.operations:
            del self.operations[conum]