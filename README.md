# redis.socketio.docker.jenkins

Socket.IO 와 Redis 를 익히려고 만든 **터미널 채팅** 연습 코드. 파일은 `server.py`, `client.py` 두 개뿐이다.
이름에 Docker·Jenkins 가 있지만 **해당 설정은 아직 없다.**

## 동작

- 서버(5001 포트)가 접속·퇴장을 알리고, 받은 메시지를 모두에게 보낸다.
- 클라이언트는 시작할 때 아이디를 묻고 `signup_or_signin` 이벤트를 보낸다.
- 서버는 Redis 에서 그 아이디를 찾고, 없으면 새로 만든다.

## 실행

```bash
pip install "python-socketio[client]" eventlet redis
docker run -p 6379:6379 redis      # 또는 로컬 Redis (localhost:6379)
python server.py                   # 터미널 1
python client.py                   # 터미널 2, 3 ...
```

## 알려진 문제

- **이전 대화 저장은 완성되지 않았다.** 퇴장할 때 대화 내용이 아니라 접속 ID 를 저장한다.
- 이미 있는 아이디로 들어오면 `접속 ID → 아이디` 기록이 없어서, 나갈 때 `r.set(None, ...)` 로 오류가 날 수 있다.
- 처음 가입하면 `login` 메시지가 문자열로 오는데 클라이언트는 `.decode()` 를 호출해서 오류가 난다.
- 비밀번호나 인증이 없고 CORS 도 모두 열려 있다. 공개 서버로 쓰지 말 것.

## 이어서 할 일

1. 아이디별 대화를 Redis 리스트(`RPUSH history:<id>`)로 저장하고 접속할 때 돌려준다.
2. `login` 응답을 항상 문자열로 통일한다 (`redis.Redis(decode_responses=True)`).
3. 화면 표시를 접속 ID 대신 아이디로 바꾼다.
4. Dockerfile, docker-compose, Jenkinsfile 추가.
