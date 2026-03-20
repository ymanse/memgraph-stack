# Memgraph Multi-Dataset Manager

Memgraph + MAGE 환경에서 여러 데이터셋을 손쉽게 전환하며 사용하는 구성.

## Directory Structure

```
memgraph/
├── .env                      ← 현재 활성 dataset/config (switch.sh가 관리)
├── docker-compose.yml        ← 모든 volume을 env 변수로 참조
├── switch.sh                 ← Dataset 전환 스크립트 (Git Bash)
├── switch.bat                ← Dataset 전환 스크립트 (CMD)
│
├── datasets/                 ← 모든 데이터셋
│   ├── _template/            ← 새 데이터셋 생성용 템플릿
│   │   ├── snapshots/
│   │   ├── data/
│   │   ├── log/
│   │   └── query_modules/
│   ├── biostar-x/            ← BioStar X 코드 그래프
│   │   ├── snapshots/
│   │   ├── data/
│   │   ├── log/
│   │   └── query_modules/
│   └── <your-dataset>/       ← 추가 데이터셋...
│
├── configs/                  ← Memgraph 설정 파일들
│   ├── default.conf          ← 개발용 (8GB, IN_MEMORY, 4 workers)
│   └── optimized.conf        ← 운영용 (50GB, ON_DISK, 16 workers)
│
├── scripts/                  ← 유틸리티 스크립트
│   ├── test_connection.py
│   └── test_mage.py
│
└── docs/                     ← 참고 문서
    ├── CONFIGURATION.md
    └── QUICK-START.md
```

## Quick Start

### 상태 확인

```bash
./switch.sh
```

현재 활성 데이터셋, config, 사용 가능한 목록을 표시합니다.

### 데이터셋 전환

```bash
# biostar-x 데이터셋으로 전환
./switch.sh biostar-x

# 데이터셋 + config 동시 변경
./switch.sh biostar-x --config optimized
```

### 새 데이터셋 생성

```bash
# 빈 데이터셋 생성 + 전환
./switch.sh my-project --create

# 생성만 하고 전환은 안 함
./switch.sh my-project --create --no-restart
```

### Windows CMD

```batch
switch.bat biostar-x
switch.bat my-project --create
switch.bat my-project --config optimized
```

## Config 설명

| Config | Mode | Memory | Workers | 용도 |
|--------|------|--------|---------|------|
| `default` | IN_MEMORY | 8GB | 4 | 개발/테스트, 빠른 시작 |
| `optimized` | ON_DISK | 50GB | 16 | 대규모 데이터, 영속성 보장 |

새 config 추가: `configs/` 에 `{name}.conf` 파일 생성 후 `--config {name}` 으로 사용.

## 새 데이터셋 추가 방법

1. **자동**: `./switch.sh my-dataset --create`
2. **수동**: `cp -r datasets/_template datasets/my-dataset`
3. 스냅샷 복원: 기존 스냅샷 파일을 `datasets/my-dataset/snapshots/` 에 복사
4. Custom 모듈: `datasets/my-dataset/query_modules/` 에 `.py` 파일 배치

## Access

| Service | URL |
|---------|-----|
| Bolt | `bolt://localhost:7687` |
| Lab UI | `http://localhost:3002` |
| Monitoring | `http://localhost:7444` |

### mgconsole

```bash
docker exec -it memgraph mgconsole
```

## Troubleshooting

```bash
# 컨테이너 로그
docker logs memgraph --tail 50

# 연결 테스트
docker exec memgraph bash -c "echo 'RETURN 1;' | mgconsole"

# 완전 초기화 (데이터 유지, 컨테이너만 재생성)
docker compose down && docker compose up -d
```
