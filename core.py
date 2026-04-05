#from sre_parse import SPECIAL_CHARS
import json, re, webbrowser, time
import threading, queue, uuid, os

from server import Server

class InputWaiter:
    def __init__(self):
        pass

class ConsoleOperation:
    def __init__(self, conum, **kwargs):
        pass

    def execute(self, **kwargs):
        pass

class Console:
    def __init__(self, extensions=[], ip='localhost', port=8080, show_browser=True):
        self.server = Server(self, ip, port)
        for extention in extensions:
            getattr(extention,'facilitate',default=lambda _ : None)(self)
        self.sessions = {}
        if show_browser:
            webbrowser.open(f'http://{ip}:{port}/page')

    def start(self):
        self.server.start()