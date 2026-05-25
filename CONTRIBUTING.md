# Contributing

## 버그 리포트 / 기능 제안

[GitHub Issues](https://github.com/d3vksy/Naipy/issues)에서 이슈를 열어주세요.

## 개발 환경 설정

```bash
git clone https://github.com/d3vksy/Naipy.git
cd Naipy

python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

pip install -e ".[dev]"
pip install -r requirements/style.txt
```

## 코드 스타일

```bash
black naipy tests
isort naipy tests
ruff check naipy tests
mypy naipy
```

## 테스트

```bash
pytest
pytest --cov=naipy  # 커버리지 포함
```

## Commit 메시지

```
<type>(<scope>): <subject>
```

타입: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`

## 문의

- Email: d3vksy@gmail.com
- GitHub Issues
