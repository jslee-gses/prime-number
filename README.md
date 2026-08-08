# ✨ Prime Number Checker (소수 판별기 스마트 웹 애플리케이션)

[![Cloudflare Pages](https://img.shields.io/badge/Deploy%20with-Cloudflare%20Pages-F38020?style=for-the-badge&logo=cloudflare&logoColor=white)](https://pages.cloudflare.com/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/HTML)

정수를 입력하면 소수 여부와 약수 목록을 스마트하게 판별해주는 **반응형 웹 애플리케이션** 및 **파이썬 콘솔 프로그램**입니다.
실수(예: `3.14`)나 문자(예: `abc`) 입력 시 사용자 친화적인 예외 알림 메시지를 제공합니다.

---

## 🌟 주요 기능 (Features)

1. **엄격한 입력값 예외 처리**:
   - 실수 입력 시: `⚠️ '3.14'는 실수입니다. 정수를 입력해주세요!` 알림 제공
   - 문자 입력 시: `⚠️ 'abc'는 문자가 포함되어 있습니다. 정수를 입력해주세요!` 알림 제공
   - 0, 1 이하의 정수 예외 분류
2. **소수 및 약수 판별 알고리즘**:
   - $\sqrt{n}$ 범위 탐색 알고리즘($O(\sqrt{n})$) 적용으로 빠르게 소수 판별
   - 소수가 아닌 경우, 약수 목록(Divisors) 시각화 제공
3. **모던 모바일/데스크톱 반응형 UI**:
   - Glassmorphism & Modern Dark Theme 디자인
   - 빠른 테스트 칩 (17, 2, 100, 997, 실수, 문자) 클릭 지원

---

## ☁️ Cloudflare Pages 배포 방법 (Deployment Guide)

본 프로젝트는 정적 웹사이트(Static Web Site)로 구성되어 있어 **Cloudflare Pages**를 통해 1분 만에 무료로 글로벌 배포가 가능합니다.

### 1단계: Cloudflare 대시보드 접속
1. [Cloudflare Pages Dashboard](https://dash.cloudflare.com/?to=/:account/pages)에 로그인합니다.
2. **[Workers & Pages]** 메뉴에서 **[Create Application]** ➔ **[Pages]** ➔ **[Connect to Git]** 선택

### 2단계: GitHub 리파지토리 연결
1. GitHub 계정 연동 후 `jslee-gses/prime-number` 리파지토리를 선택합니다.
2. **[Begin setup]** 클릭

### 3단계: 빌드 설정 (Build Settings)
| 설정 항목 | 입력 값 |
| :--- | :--- |
| **Project name** | `prime-number` (또는 원하는 서비스명) |
| **Production branch** | `main` |
| **Framework preset** | `None` (기본값) |
| **Build command** | *(비워둠)* |
| **Build output directory** | `/` (루트 디렉토리) |

### 4단계: 배포 완료
- **[Save and Deploy]** 버튼을 누르면 즉시 글로벌 CDN에 배포되며 제공되는 `*.pages.dev` 주소를 통해 웹 앱 접속이 가능해집니다!

---

## 🖥️ 로컬 실행 방법 (Local Usage)

### 웹 버전 실행
`index.html` 파일을 브라우저로 열어서 바로 실행할 수 있습니다.

### 파이썬 터미널 버전 실행
```bash
python prime_checker_app.py
```

---

## 📁 프로젝트 구조
```text
.
├── index.html            # 웹 애플리케이션 (HTML5 / Vanilla CSS / JS)
├── prime_checker_app.py  # 파이썬 콘솔용 애플리케이션
└── README.md             # 프로젝트 설명 및 배포 가이드 문서
```

---

### 📝 License
Distributed under the MIT License.