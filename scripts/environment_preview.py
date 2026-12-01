"""Original SVG environment exploration; no third-party or generative imagery."""
from pathlib import Path
import random
r=random.Random(1701)
palette=['#A3B397','#8AA78C','#9CAC8A','#839E81']
leaves=[]
for cx,cy in [(80,122),(220,135),(1385,135),(1534,185),(1420,285)]:
    for _ in range(26):
        x=cx+r.randint(-105,105); y=cy+r.randint(-75,75);rx=r.randint(13,28);ry=r.randint(8,17)
        leaves.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{r.choice(palette)}" opacity=".8"/>')
roof=''.join(f'<path d="M{x} 260 l-45 115" stroke="#758482" stroke-width="3" opacity=".45"/>' for x in range(415,1310,27))
wallstains=''.join(f'<path d="M{x} {y} q 16 -7 31 1" stroke="#BAAF99" stroke-width="2" opacity=".45" fill="none"/>' for x,y in [(475,431),(825,471),(1194,411),(583,526),(1094,558)])
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#C8D7C7"/><stop offset="1" stop-color="#E9E6D3"/></linearGradient><linearGradient id="ground" x2="0" y2="1"><stop stop-color="#C5B99C"/><stop offset="1" stop-color="#B6A587"/></linearGradient></defs>
<rect width="1600" height="900" fill="url(#sky)"/>
<path d="M0 450 Q125 398 246 443 Q364 391 456 442 L1540 446 L1600 410 V900 H0Z" fill="#9BAF98"/>
<path d="M0 525 Q260 490 480 526 Q920 497 1600 519 V900 H0Z" fill="url(#ground)"/>
<!-- house depth: main wall, roof, shaded veranda and floor -->
<path d="M392 350 L1292 350 L1292 623 L392 623Z" fill="#DFD2B8" stroke="#52665E" stroke-width="5"/>
<path d="M368 351 L418 258 L1273 258 L1336 351Z" fill="#879894" stroke="#4D615C" stroke-width="5"/>{roof}
<path d="M367 352 L1337 352 L1331 366 L373 366Z" fill="#667A75"/>
<path d="M394 367 H1291 V422 H394Z" fill="#A89F8D" opacity=".3"/>
{wallstains}
<path d="M450 620 L1288 620 L1366 663 L388 663Z" fill="#928E7E" stroke="#64746A" stroke-width="4"/>
<path d="M389 663 L1366 663 L1382 682 L381 682Z" fill="#B8AD98"/>
<!-- doorway -->
<path d="M748 384 H948 V620 H748Z" fill="#5C706A" stroke="#465C55" stroke-width="7"/>
<path d="M760 396 H935 V620 H760Z" fill="#817E6C"/><path d="M771 402 H928 V617 H771Z" fill="#D0C2A5"/>
<path d="M782 406 L917 406 L917 615 H782Z" fill="#A5B9AE"/>
<path d="M796 419 Q845 398 903 419 L903 613 H796Z" fill="#7D958B"/>
<path d="M852 408 V614 M786 503 H915" fill="none" stroke="#667F76" stroke-width="4"/>
<!-- window grill -->
<path d="M485 417 H667 V555 H485Z" fill="#768D83" stroke="#586D64" stroke-width="7"/>
<path d="M494 425 H658 V547 H494Z" fill="#B6C8B4"/><path d="M522 427 V546 M550 427 V546 M578 427 V546 M606 427 V546 M634 427 V546 M493 462 H660 M493 507 H660" stroke="#596F66" stroke-width="4"/>
<!-- second window -->
<path d="M1042 419 H1217 V555 H1042Z" fill="#798D81" stroke="#586D64" stroke-width="7"/>
<path d="M1050 427 H1208 V547 H1050Z" fill="#BDCCB6"/><path d="M1074 428 V547 M1103 428 V547 M1132 428 V547 M1161 428 V547 M1190 428 V547 M1051 466 H1208 M1051 510 H1208" stroke="#596F66" stroke-width="4"/>
<!-- veranda posts -->
<path d="M431 356 L431 646 M1261 356 L1261 646" stroke="#62776D" stroke-width="12"/><path d="M432 357 L432 640 M1263 357 L1263 640" stroke="#E1D5BD" stroke-width="4"/>
<!-- wooden chair -->
<path d="M1096 536 L1091 622 M1194 536 L1203 623 M1099 552 L1191 552 M1100 577 H1192 M1100 538 Q1143 529 1193 538 V582 H1099Z" fill="#A1755C" stroke="#465B53" stroke-width="6"/>
<path d="M1109 542 V578 M1136 540 V578 M1165 540 V578 M1185 542 V578" stroke="#DEBD94" stroke-width="3"/>
<!-- water jar and pot -->
<ellipse cx="542" cy="638" rx="44" ry="7" fill="#7B7F6D" opacity=".3"/><path d="M520 581 L530 575 H557 L568 581 L571 593 Q584 617 568 632 Q549 642 527 633 Q511 619 520 594Z" fill="#B9694D" stroke="#53675D" stroke-width="4"/><ellipse cx="544" cy="581" rx="23" ry="5" fill="#DF9C78" stroke="#53675D" stroke-width="3"/>
<!-- basket of greens -->
<ellipse cx="732" cy="698" rx="55" ry="9" fill="#7C7D66" opacity=".3"/><path d="M681 654 Q728 637 781 654 L768 690 Q730 708 694 690Z" fill="#C09664" stroke="#596D60" stroke-width="4"/><path d="M690 665 Q730 676 774 664 M695 680 Q732 690 768 679 M711 655 L718 693 M742 654 L746 696" fill="none" stroke="#99744F" stroke-width="3"/><path d="M703 648 Q691 621 711 628 Q719 633 723 648 M728 648 Q724 609 741 621 Q752 628 744 650 M752 649 Q764 619 775 633 Q780 645 765 653" fill="#718F68" stroke="#5E795F" stroke-width="3"/>
<!-- layered foreground tree canopy and branches -->
<path d="M0 0 H154 L135 134 Q100 205 27 255 L0 284Z M1600 0 H1482 Q1459 75 1503 141 L1600 194Z" fill="#758E78" opacity=".8"/>
<g>{''.join(leaves)}</g>
<!-- foreground foliage and path -->
<path d="M0 770 Q115 714 235 766 Q316 784 371 900 H0Z M1600 729 Q1498 696 1430 753 Q1366 805 1326 900 H1600Z" fill="#7B9676"/>
<path d="M261 900 Q422 738 664 714 Q805 703 925 714" fill="none" stroke="#D2C6A8" stroke-width="38" opacity=".35"/>
<g fill="#D9C9A9" opacity=".55"><ellipse cx="440" cy="770" rx="13" ry="3"/><ellipse cx="923" cy="753" rx="16" ry="3"/><ellipse cx="1091" cy="808" rx="17" ry="4"/></g>
<rect x="40" y="40" width="475" height="86" rx="8" fill="#F3EADB" opacity=".93"/><text x="60" y="74" fill="#283B42" font-family="Georgia,serif" font-size="25">Amena’s house · direction draft</text><text x="61" y="103" fill="#648078" font-family="Arial,sans-serif" font-size="16">Original SVG / wide study / not final or approved</text>
</svg>'''
Path('approvals/environment_designs/village_house_early.svg').write_text(svg,encoding='utf8')
print('Early environment study written.')
