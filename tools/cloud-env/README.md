# 테스트를 클라우드 세션에서 돌리기

커밋하지 않은 수정과 추적하지 않는 파일이 없는 작업 폴더에서 띄운다. 모든 로컬 브랜치가 함께 올라가고 구독 사용량을 쓴다.

맥과 같은 bash 3.2 는 `ftp.gnu.org` 에서, 안 되면 `ftpmirror.gnu.org` 에서 받아 짓는다. 클라우드의 네트워크 설정이 둘 다 막으면 리눅스의 bash 로 돈다.

```bash
CCR_FORCE_BUNDLE=1 claude --cloud "<시킬 말>"
```

## 시킬 말

`<커밋>` 만 맡길 커밋의 전체 해시로 바꾸고 나머지는 그대로 보낸다.

~~~text
이 레포의 전체 테스트를 커밋 <커밋> 에서 돌리고 결과 줄만 보여 줘. 파일을 고치거나 커밋하지 마.

1. `bash tools/cloud-env/setup.sh` 를 돌리고 나온 줄을 그대로 보여 줘. `못 갖춤` 줄이 있어도 다시 돌리거나 다른 방법으로 깔지 말고 다음으로 가. bash 를 못 갖췄으면 리눅스의 bash 로 도는 것이니 그 사실을 알려 줘.
2. 테스트를 돌릴 사본을 만들어 줘.

   git clone --no-local . /home/suite/repo
   git -C /home/suite/repo checkout -q --detach <커밋>
   git show-ref --verify -q refs/heads/main && git -C /home/suite/repo remote set-head origin main
   chown -R suite: /home/suite/repo

3. 아래 명령을 백그라운드로 돌려 줘. 시간 한도(timeout)는 두 시간(7200000)으로 늘려(기본은 30분이다). 끝났다는 알림이 올 때까지 기다리고, 그동안 끝났는지 되풀이해 확인하지 마.

   runuser -u suite -- env HOME=/home/suite LANG=en_US.UTF-8 SSL_CERT_FILE=/home/suite/ca-bundle.crt PATH="/opt/suite-bash/bin:$PATH" bash -c 'cd /home/suite/repo && bash tools/suite/run-all.sh > ../suite.out 2> ../suite.err; echo "rc $?" >> ../suite.err'

4. 끝나면 결과 줄을 모아 줄 수를 보여 줘.

   grep -hE '^(FAILED|SKIPPED|SUITE|알림:) ' /home/suite/suite.out /home/suite/suite.err > /home/suite/lines.txt; wc -l < /home/suite/lines.txt

5. 그 파일을 30줄씩 끝까지 출력해 줘. 한 번에 모두 출력하면 뒤가 잘리니, 30줄마다 Bash 를 따로 불러 줘. 줄이거나 요약하지 말고, 출력을 답에 옮겨 적지 마.

   sed -n '1,30p' /home/suite/lines.txt
   sed -n '31,60p' /home/suite/lines.txt

6. 마지막으로 이 두 명령을 한 번에 돌리고 「끝」 이라고만 답해.

   tail -n 1 /home/suite/suite.err
   echo "LIST $(cat /home/suite/suite.out /home/suite/suite.err | LC_ALL=C sed -nE 's/^(FAILED|SKIPPED) //p' | LC_ALL=C sort | cksum)"
~~~

## 일부만 돌릴 때

시킬 말의 첫 줄에서 「전체 테스트를」 을 「고른 테스트를」 로 바꾸고, 2번 명령 끝에 아래 줄을 더한다. 파일은 레포 뿌리 기준 경로이고, 셸이 이름을 풀지 않게 하나씩 작은따옴표로 감싼다. 이름 안의 작은따옴표는 `'\''` 로 적는다.

~~~text
   printf '%s: x\n' '<테스트 파일>' '<테스트 파일>' > /home/suite/only.txt
~~~

3번 명령의 `bash tools/suite/run-all.sh` 앞에 `SUITE_ONLY_FAILED_FILE=/home/suite/only.txt` 를 붙인다. `SUITE` 줄의 파일 수가 적은 파일 수와 같은지 본다.

## 결과 읽기

Claude 의 설명이 아니라 5번과 6번 명령의 출력을 읽는다. `SUITE` 줄의 커밋이 맡긴 커밋과 같고, `FAILED` · `SKIPPED` 줄 수가 `SUITE` 줄의 수와 같을 때만 결과로 쓴다. `LIST` 줄은 그 줄들의 체크섬이다. 옮긴 줄로 같은 값을 내 견준다. 실패의 자세한 출력은 같은 세션에 `claude -p "<글>" --cloud <세션>` 으로 청한다.
