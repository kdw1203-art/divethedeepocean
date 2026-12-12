"""지역·나라별 다이빙 안내(/dive/…)의 범위. 포인트 페이지 빵부스러기와 지역 페이지가 같이 씀"""

# (주소, 한글 이름, 영어 이름, 포함 규칙) — 규칙: 나라 이름 또는 한국 세부 지역
REGIONS = [
    ('korea', '국내 바다', 'Korea', 'KR'),
    ('jeju', '제주', 'Jeju', 'KR-jeju'),
    ('east-sea', '동해', 'East Sea (Korea)', 'KR-east'),
    ('south-sea', '남해·서남해', 'South Sea (Korea)', 'KR-south'),
    ('japan', '일본', 'Japan', '일본'),
    ('taiwan', '대만', 'Taiwan', '대만'),
    ('philippines', '필리핀', 'Philippines', '필리핀'),
    ('indonesia', '인도네시아', 'Indonesia', '인도네시아'),
    ('thailand', '태국', 'Thailand', '태국'),
    ('malaysia', '말레이시아', 'Malaysia', '말레이시아'),
    ('vietnam', '베트남', 'Vietnam', '베트남'),
    ('palau', '팔라우', 'Palau', '팔라우'),
    ('guam-saipan', '괌·사이판', 'Guam & Saipan', '미국령'),
    ('maldives', '몰디브', 'Maldives', '몰디브'),
    ('egypt', '이집트', 'Egypt', '이집트'),
    ('australia', '호주', 'Australia', '호주'),
    ('united-states', '미국', 'United States', '미국'),
    ('mexico', '멕시코', 'Mexico', '멕시코'),
    ('bonaire-curacao', '보네르·퀴라소', 'Bonaire & Curaçao', '네덜란드령'),
    ('south-africa', '남아프리카공화국', 'South Africa', '남아프리카공화국'),
    ('french-polynesia', '프랑스령 폴리네시아', 'French Polynesia', '프랑스령 폴리네시아'),
    ('bahamas', '바하마', 'Bahamas', '바하마'),
    ('cayman-bvi', '케이맨·버진아일랜드', 'Cayman & British Virgin Islands', '영국령'),
]


def is_pool(s):
    return '잠수풀' in s['kind']


def kr_sub(s):
    """한국 바다 포인트를 제주·동해·남해로 나눔"""
    if s['lat'] < 33.7:
        return 'KR-jeju'
    if s['lon'] >= 128.4 and s['lat'] >= 35.5:
        return 'KR-east'
    return 'KR-south'


def in_region(s, rule):
    if s['country'] == '대한민국':
        if is_pool(s):
            return False
        return rule == 'KR' or rule == kr_sub(s)
    return rule == s['country']


def members(rule, spots):
    return [s for s in spots if in_region(s, rule)]


def crumb_region(s):
    """포인트 페이지 빵부스러기에 쓰는 지역 (한국은 세부 지역)"""
    for slug, ko, en, rule in REGIONS:
        if rule == 'KR':
            continue
        if in_region(s, rule):
            return slug, ko, en
    return None
