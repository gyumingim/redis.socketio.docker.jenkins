#!/usr/bin/env python3
import socketio
import eventlet
import redis

r = redis.Redis(host='localhost', port=6379, db=0)

# Socket.IO 서버 인스턴스 생성
sio = socketio.Server(cors_allowed_origins='*')
app = socketio.WSGIApp(sio)

@ sio.event
def connect(sid, environ):
    print(f"[+] 연결됨: {sid}")
    sio.emit('user_joined', f"{sid} 님이 입장했습니다.")

@ sio.event
def message(sid, data):
    # 받은 메시지를 broadcast
    print(f"[{sid}] {data}")
    sio.emit('message', {'from': sid, 'msg': data})

@ sio.event
def disconnect(sid):
    print(f"[-] 연결 종료: {sid}")
    r.set(r.get(sid), sid)
    r.delete(sid)
    sio.emit('user_left', f"{sid} 님이 퇴장했습니다.")

@sio.event
def signup_or_signin(sid, data):
    print(f"[서버] 받은 데이터 from {sid}: {data}")
    before_typing = ""

    if r.get(data['id']):
        before_typing = r.get(data['id'])
        pass
    else:
        r.set(sid, data['id'])
        r.set(data['id'], "")

    sio.emit('login', {'msg': before_typing}, to=sid)

    



if __name__ == '__main__':
    print("Server listening on 0.0.0.0:5001")
    # eventlet WSGI 서버로 구동
    eventlet.wsgi.server(eventlet.listen(('0.0.0.0', 5001)), app)
