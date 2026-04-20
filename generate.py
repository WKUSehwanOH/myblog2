from pathlib import Path
base = Path('/mnt/data/grad_blog_expand')

style = '''
:root {
  --bg: #f5f7fb;
  --card: #ffffff;
  --text: #1f2937;
  --sub: #4b5563;
  --accent: #2563eb;
  --border: #dbe3f0;
}
* { box-sizing: border-box; }
body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; background: var(--bg); color: var(--text); line-height: 1.75; }
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
header { background: linear-gradient(135deg, #1d4ed8, #2563eb 45%, #60a5fa); color: white; padding: 42px 0 28px; }
.container { width: min(1100px, calc(100% - 32px)); margin: 0 auto; }
nav { margin-top: 16px; display: flex; flex-wrap: wrap; gap: 10px; }
nav a { color: white; padding: 9px 14px; border: 1px solid rgba(255,255,255,0.28); border-radius: 999px; background: rgba(255,255,255,0.08); }
main { padding: 28px 0 50px; }
.card { background: var(--card); border: 1px solid var(--border); border-radius: 18px; padding: 24px; margin-bottom: 18px; box-shadow: 0 8px 24px rgba(30,41,59,0.05); }
.hero { padding: 28px; }
.grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 16px; }
.grid-3 { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 14px; }
.list-grid { display:grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 14px; }
.mini-card { background: #f8fbff; border: 1px solid var(--border); border-radius: 14px; padding: 16px; }
.badge { display:inline-block; padding: 5px 10px; border-radius:999px; background:#dbeafe; color:#1d4ed8; font-size:14px; margin-bottom:10px; }
footer { background:#e8eefb; padding: 24px 0; color:#334155; }
ol, ul { padding-left: 22px; }
blockquote { margin: 0; padding: 16px 20px; background:#eff6ff; border-left: 5px solid #2563eb; border-radius: 10px; }
.page-links { display:flex; justify-content:space-between; gap:12px; flex-wrap:wrap; margin-top:24px; }
.page-links a { background:#eff6ff; padding:10px 14px; border-radius: 12px; border:1px solid #bfdbfe; }
.small { color: var(--sub); font-size: 15px; }
@media (max-width: 860px) { .grid-2, .grid-3, .list-grid { grid-template-columns: 1fr; } }
'''
(base / 'style.css').write_text(style, encoding='utf-8')

categories = [
("진로 방향", [
("대학원을 목표로 하는 이유 구체화", "대학원 진학 동기를 막연한 꿈이 아니라 학업 목표, 연구 목표, 진로 목표로 나누어 정리한다."),
("취업과 대학원 사이의 차이", "바로 취업하는 길과 대학원에 진학하는 길의 장단점을 비교해 본다."),
("석사와 박사의 차이", "석사 과정과 박사 과정이 무엇을 배우고 어떤 진로로 이어지는지 이해한다."),
("연구자가 맞는 성향인지 점검하기", "스스로 질문을 만들고 오래 고민하는 성향이 있는지 점검한다."),
("장기 목표를 문장으로 만들기", "5년 뒤와 10년 뒤 자신의 모습을 글로 적으며 방향성을 구체화한다."),
]),
("전공 기초", [
("프로그래밍 언어 기초 다지기", "파이썬, C, 자바 중 최소 한 언어는 문법을 넘어 문제 해결 도구로 익혀야 한다."),
("자료구조를 왜 배우는가", "효율적인 프로그램을 만들기 위해 배열, 스택, 큐, 트리, 그래프의 개념을 이해한다."),
("알고리즘 공부 습관 만들기", "문제를 작은 단위로 나누고 시간복잡도를 생각하는 습관을 기른다."),
("운영체제와 컴퓨터 구조의 중요성", "소프트웨어가 하드웨어 위에서 어떻게 동작하는지 이해하면 전공 이해가 깊어진다."),
("데이터베이스 기본기", "테이블 설계, SQL, 정규화 개념은 프로젝트와 연구 모두에서 자주 활용된다."),
]),
("학점 관리", [
("대학원 준비에서 학점이 중요한 이유", "학점은 꾸준함과 기초 학업 역량을 보여주는 가장 기본적인 지표다."),
("전공 과목 우선순위 세우기", "모든 과목을 똑같이 보기보다 전공 핵심 과목에 더 큰 비중을 두어 관리한다."),
("시험 대비보다 이해 중심 공부", "단기 암기보다 개념 이해를 목표로 해야 나중에 연구에도 도움이 된다."),
("노트 정리와 복습 루틴", "수업 직후 10분 정리와 주간 복습이 학점과 실력 모두를 높인다."),
("팀플과 발표 과목 활용법", "협업 과목에서도 주도적으로 정리와 발표를 맡으면 포트폴리오가 된다."),
]),
("프로젝트", [
("작은 프로젝트부터 시작하기", "완벽한 대형 프로젝트보다 직접 끝까지 만든 경험이 더 중요하다."),
("웹 개발 프로젝트 경험 쌓기", "HTML, CSS, JavaScript 기반의 간단한 웹사이트 제작은 좋은 시작점이 된다."),
("깃허브 포트폴리오 정리", "프로젝트 결과물과 README를 잘 정리하면 성장 기록이 된다."),
("오류를 기록하는 습관", "에러 해결 과정을 메모해 두면 같은 문제를 다시 만났을 때 큰 도움이 된다."),
("팀 프로젝트에서 맡아볼 역할", "기획, 프론트엔드, 백엔드, 문서화 중 어떤 역할에 강한지 파악한다."),
]),
("연구 경험", [
("연구 경험은 왜 필요한가", "대학원은 수업만 듣는 곳이 아니라 연구를 수행하는 곳이기 때문이다."),
("관심 분야를 찾는 방법", "인공지능, 보안, 데이터, 시스템 등 여러 분야를 넓게 접한 뒤 좁혀 간다."),
("논문을 처음 읽는 법", "초록, 문제 정의, 방법, 결과 순서로 읽으면 논문 구조를 이해하기 쉽다."),
("교수님께 질문하는 방법", "막연한 질문보다 배운 내용과 궁금한 점을 정리해서 묻는 습관이 중요하다."),
("학부 연구생을 준비하는 태도", "연구실에 들어가기 전에는 성실함, 기초 지식, 소통 능력을 보여주는 것이 중요하다."),
]),
("영어와 문서 작성", [
("전공 영어가 필요한 이유", "논문과 기술 문서는 영어로 된 자료가 많기 때문에 기본 독해력이 필요하다."),
("영어 논문 초록 읽기 연습", "짧은 초록부터 읽으며 전공 영어 표현에 익숙해질 수 있다."),
("기술 문서 읽는 습관", "공식 문서를 읽는 능력은 프로젝트와 연구 모두에서 큰 자산이 된다."),
("보고서 쓰기 능력 키우기", "좋은 결과를 내도 문서로 정리하지 못하면 전달력이 떨어진다."),
("발표 자료 만드는 법", "슬라이드에는 핵심만 담고, 말로 보완하는 방식이 이해를 높인다."),
]),
("대외 활동", [
("동아리와 스터디 활용", "혼자 공부하기 어려운 전공 과목은 함께 공부하며 동기부여를 얻을 수 있다."),
("공모전과 해커톤의 장점", "짧은 기간 안에 아이디어를 구현해 보는 경험은 실전 감각을 키운다."),
("멘토를 만나는 방법", "선배, 교수님, 현업자와의 대화는 진로 시야를 넓혀 준다."),
("학교 프로그램 적극 활용", "특강, 비교과 프로그램, 튜터링 등을 적극 활용하면 경험 폭이 넓어진다."),
("방학을 허투루 쓰지 않는 법", "방학은 부족한 과목을 보완하고 프로젝트를 완성하기 가장 좋은 시기다."),
]),
("지원 준비", [
("대학원 진학 정보 모으기", "관심 대학과 연구실, 교수님의 연구 분야를 미리 조사해 둔다."),
("자기소개서 초안 미리 쓰기", "지원 직전에 쓰기보다 학부 때 활동을 하며 꾸준히 업데이트한다."),
("이력서와 포트폴리오 정리", "연구실 지원이나 대학원 면담 전에는 핵심 경험을 한 장으로 정리할 수 있어야 한다."),
("면담 준비 질문 정리", "왜 이 연구실을 희망하는지, 무엇을 공부했는지를 명확히 말할 수 있어야 한다."),
("추천서를 받을 준비", "교수님과의 꾸준한 소통과 성실한 수업 태도가 추천서의 기반이 된다."),
]),
("생활 관리", [
("시간 관리 습관", "학업, 프로젝트, 휴식을 균형 있게 관리하려면 주간 계획표가 필요하다."),
("슬럼프가 왔을 때 대처", "의욕이 떨어질 때는 목표를 아주 작은 단위로 나누는 것이 효과적이다."),
("꾸준함을 만드는 기록", "매주 한 줄이라도 공부 기록을 남기면 성장의 흐름이 보인다."),
("협업 태도와 인간관계", "좋은 연구와 프로젝트는 실력뿐 아니라 신뢰와 소통에서 시작된다."),
("건강 관리도 실력이다", "수면, 식사, 운동이 무너지면 공부 효율도 오래 유지되기 어렵다."),
]),
("진학 후 적응", [
("대학원 첫 학기 적응 전략", "새로운 연구 환경에 적응하기 위해 일정 관리와 소통 방식을 빠르게 익혀야 한다."),
("연구실 문화 이해하기", "연구실마다 회의 방식과 협업 문화가 다르므로 관찰과 존중이 중요하다."),
("연구 주제 좁혀 가는 법", "처음부터 완벽한 주제를 찾기보다 읽고 실험하며 조금씩 구체화한다."),
("세미나에서 배우는 태도", "모르는 내용을 숨기지 않고 질문과 기록으로 연결하는 자세가 필요하다."),
("오래 가는 연구 습관 만들기", "짧은 몰입보다 꾸준한 읽기, 실험, 정리가 더 큰 성과로 이어진다."),
]),
]

flat=[]
for cat, items in categories:
    for title, summary in items:
        flat.append((cat, title, summary))
assert len(flat)==50, len(flat)

def page_template(title, subtitle, body, extra_nav=''):
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <link rel="stylesheet" href="style.css" />
</head>
<body>
  <header>
    <div class="container">
      <h1>{title}</h1>
      <p>{subtitle}</p>
      <nav>
        <a href="index.html">홈</a>
        <a href="page1.html">왜 대학원인가</a>
        <a href="page2.html">학부 때 준비할 것</a>
        <a href="page3.html">실행 계획</a>
        <a href="guide.html">50개 세부 페이지</a>
        {extra_nav}
      </nav>
    </div>
  </header>
  <main class="container">{body}</main>
  <footer><div class="container"><p>© 2026 원광대학교 공학3계열 학생의 대학원 준비 블로그</p></div></footer>
</body>
</html>'''

# guide page
sections=[]
page_num=4
for cat, items in categories:
    cards=[]
    for t,s in items:
        cards.append(f'<div class="mini-card"><span class="badge">추가 페이지 {page_num}</span><h3><a href="page{page_num}.html">{t}</a></h3><p>{s}</p></div>')
        page_num += 1
    sections.append(f'<section class="card"><h2>{cat}</h2><div class="list-grid">{"".join(cards)}</div></section>')

guide_body = f'''
<section class="hero card">
  <h2>세분화된 50개 추가 페이지 안내</h2>
  <p>기존 블로그의 주제를 더 촘촘하게 나누어, 대학원 준비를 위한 세부 실천 항목을 50개 페이지로 확장했다. 각 페이지는 하나의 주제에 집중하도록 구성했으며, 전공 기초부터 연구실 지원 준비까지 단계적으로 읽을 수 있게 만들었다.</p>
  <p class="small">읽는 방법: 관심 있는 항목부터 골라 읽어도 좋고, 진로 방향 → 전공 기초 → 프로젝트 → 연구 경험 → 지원 준비 순서로 읽어도 좋다.</p>
</section>
{''.join(sections)}
'''
(base / 'guide.html').write_text(page_template('50개 세부 페이지 모음', '대학원 준비를 위한 세분화 학습 아카이브', guide_body), encoding='utf-8')

why_map = {
    '진로 방향': '진로를 막연하게 생각하면 학기마다 우선순위가 흔들리기 쉽다. 따라서 지금 단계에서 이 주제를 스스로 설명할 수 있어야 앞으로의 선택이 분명해진다.',
    '전공 기초': '대학원에서 요구하는 연구 역량도 결국 탄탄한 전공 기본기 위에서 자란다. 기초가 약하면 프로젝트와 논문 이해가 모두 느려질 수 있다.',
    '학점 관리': '학점은 단순 숫자가 아니라 기본 개념을 얼마나 꾸준히 소화했는지를 보여주는 신호가 된다. 특히 전공 핵심 과목 성적은 이후 연구실 지원에도 영향을 줄 수 있다.',
    '프로젝트': '프로젝트 경험은 배운 내용을 실제로 적용해 보는 과정이다. 결과물뿐 아니라 계획, 구현, 오류 수정, 문서화까지 전부 중요한 학습 경험이 된다.',
    '연구 경험': '연구는 정답을 외우는 공부와 다르게 스스로 질문을 만들고 검증하는 과정이다. 그래서 미리 연구의 흐름을 접해 보는 것이 중요하다.',
    '영어와 문서 작성': '전공 영어와 문서 작성 능력은 실력을 다른 사람에게 전달하는 도구다. 기술과 연구는 결국 읽고, 쓰고, 설명하는 과정과 함께 간다.',
    '대외 활동': '교실 밖 경험은 시야를 넓히고, 협업과 실전 감각을 키워 준다. 스스로 할 수 있는 일의 범위를 넓히는 데 큰 도움이 된다.',
    '지원 준비': '지원 준비는 원서 직전에 갑자기 시작하는 것이 아니라 학부 생활 전체를 정리하는 과정이다. 미리 준비할수록 선택의 폭이 넓어진다.',
    '생활 관리': '꾸준히 성장하려면 실력 못지않게 생활 리듬이 중요하다. 좋은 습관은 긴 시간 동안 공부를 지속할 수 있게 만든다.',
    '진학 후 적응': '대학원 합격 이후에도 적응과 학습은 계속된다. 진학 후의 생활을 미리 상상해 보면 지금 무엇을 준비해야 하는지도 더 선명해진다.',
}

for i, (cat, title, summary) in enumerate(flat, start=4):
    prev_link = 'guide.html' if i == 4 else f'page{i-1}.html'
    next_link = 'guide.html' if i == 53 else f'page{i+1}.html'
    extra = f'<a href="{prev_link}">이전</a><a href="{next_link}">다음</a>'
    practice = [
        '이번 학기에 이 주제와 연결되는 행동 한 가지를 적어 본다.',
        '관련 수업, 책, 강의, 문서 중 하나를 정해 1주일 안에 시작한다.',
        '깃허브, 노션, 메모장 중 편한 도구에 학습 기록을 남긴다.',
        '한 달 뒤 스스로 돌아볼 수 있도록 체크 기준을 만든다.'
    ]
    body = f'''
<section class="hero card">
  <span class="badge">카테고리: {cat}</span>
  <h2>{title}</h2>
  <p>{summary}</p>
</section>
<section class="card">
  <h2>왜 중요한가</h2>
  <p>{why_map[cat]}</p>
  <p>특히 <strong>{title}</strong>은 원광대학교 공학3계열에서 컴퓨터소프트웨어공학과로 진학하려는 학생에게 중요한 연결 고리가 된다. 지금 배우는 내용과 앞으로 하고 싶은 연구 사이를 이어 주기 때문이다.</p>
</section>
<section class="card">
  <h2>어떻게 준비할까</h2>
  <ol>{''.join(f'<li>{x}</li>' for x in practice)}</ol>
  <p>중요한 것은 완벽하게 시작하는 것이 아니라, 작은 행동을 반복하면서 이 주제를 자기 경험으로 바꾸는 것이다. 한 번에 큰 성과를 내려고 하기보다 학기 단위로 누적시키는 태도가 더 현실적이다.</p>
</section>
<section class="card">
  <h2>나의 적용 방향</h2>
  <p>나는 이 주제를 단순한 정보 정리가 아니라 실제 실행 항목으로 받아들이고 싶다. 따라서 앞으로 수업 선택, 방학 계획, 프로젝트 주제, 교수님 상담, 진로 탐색을 할 때도 <strong>{title}</strong>과 연결해 생각할 것이다.</p>
  <blockquote>작은 준비가 쌓이면 대학원 진학은 먼 목표가 아니라 구체적인 경로가 된다.</blockquote>
  <div class="page-links"><a href="guide.html">목록으로</a><a href="{prev_link}">이전 페이지</a><a href="{next_link}">다음 페이지</a></div>
</section>
'''
    (base / f'page{i}.html').write_text(page_template(title, '대학원 준비를 위한 세부 주제 정리', body, extra), encoding='utf-8')

# update original pages
index = (base / 'index.html').read_text(encoding='utf-8')
index = index.replace('</nav>', '<a href="guide.html">50개 세부 페이지</a></nav>')
index = index.replace('</ol>', '<li><strong>세부 주제 50선</strong> - 대학원 준비를 더 작은 단위로 나눈 확장 페이지</li></ol>')
index = index.replace('</main>', '<section class="card"><h2>확장된 블로그 특징</h2><div class="grid-3"><div class="mini-card"><h3>총 페이지 수</h3><p>기존 4페이지 + 추가 50페이지 + 목록 페이지로 더 풍부하게 구성했다.</p></div><div class="mini-card"><h3>주제 세분화</h3><p>학점, 전공기초, 연구경험, 영어, 지원 준비 등을 각각 따로 읽을 수 있다.</p></div><div class="mini-card"><h3>과제 제출 적합</h3><p>정적 HTML 구조라 GitHub Pages와 Vercel에 바로 배포 가능하다.</p></div></div></section></main>')
(base / 'index.html').write_text(index, encoding='utf-8')
for fn in ['page1.html','page2.html','page3.html']:
    txt=(base/fn).read_text(encoding='utf-8').replace('</nav>', '<a href="guide.html">50개 세부 페이지</a></nav>')
    (base/fn).write_text(txt, encoding='utf-8')

(base/'README.md').write_text('''# 확장 블로그 배포 가이드

이 폴더는 정적 HTML/CSS로 만든 블로그 사이트입니다.

## 포함 파일
- index.html
- page1.html ~ page53.html
- guide.html
- style.css

## GitHub Pages 배포
1. GitHub에서 Public 저장소 생성
2. 압축을 풀고 모든 파일 업로드
3. Settings → Pages 이동
4. Source: Deploy from a branch 선택
5. Branch: main / root 선택 후 Save
6. 생성된 URL 제출

## Vercel 배포
1. GitHub 저장소에 업로드
2. Vercel에서 New Project 선택
3. 해당 저장소 import
4. 별도 빌드 설정 없이 바로 Deploy
5. 생성된 URL 제출
''', encoding='utf-8')
