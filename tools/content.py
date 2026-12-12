# -*- coding: utf-8 -*-
"""돈·더치페이 논쟁 — 콘텐츠 설정과 사연 조립"""

from items_a import ITEMS_A
from items_b import ITEMS_B

SITE_KEY = "money-debate"
BADGE_ALL = "전체"

FACETS = [
    ("all", "전체"),
    ("split", "더치페이·정산"),
    ("gift", "경조사·선물"),
    ("trip", "여행·모임 회비"),
    ("money", "친구·연인 돈"),
]

ITEMS = ITEMS_A + ITEMS_B
