"""Independent friendly-cartoon home environment study, original SVG shapes."""
from pathlib import Path
I='#4B4A40'
leaves=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}" transform="rotate({angle} {x} {y})"/>' for x,y,rx,ry,col,angle in [
 (1360,250,70,28,'#668F6A',-48),(1418,253,80,29,'#7EA37A',25),(1350,325,65,23,'#6F986E',-18),(1460,332,70,26,'#89AB78',-42),(1450,402,80,29,'#729968',12),(1290,400,63,22,'#80A779',-40),(1530,223,65,25,'#8AAD80',25),(1490,279,68,23,'#739C70',-35)])
rooflines=''.join(f'<path d="M{x} 248 l-28 125" stroke="#A65F4D" stroke-width="2" opacity=".45"/>' for x in range(290,1131,47))
walllines=''.join(f'<path d="M265 {y} H1109" stroke="#D7B494" stroke-width="2" opacity=".7"/>' for y in range(402,666,42))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#A8D0C8"/><stop offset="1" stop-color="#EDF0D5"/></linearGradient><linearGradient id="earth" x2="0" y2="1"><stop stop-color="#D5B588"/><stop offset="1" stop-color="#BE916B"/></linearGradient></defs>
<rect width="1600" height="900" fill="url(#sky)"/><circle cx="1260" cy="137" r="56" fill="#F9E4B1" opacity=".8"/>
<path d="M0 406 Q150 335 310 391 Q466 315 630 385 Q819 320 963 386 Q1161 317 1338 379 Q1470 327 1600 363 V610 H0Z" fill="#9CB995"/>
<path d="M0 486 Q180 430 300 470 Q460 416 630 474 Q830 415 970 466 Q1195 421 1370 474 Q1512 425 1600 459 V680 H0Z" fill="#80A987"/>
<path d="M0 650 Q650 590 1030 644 Q1338 605 1600 653 V900 H0Z" fill="url(#earth)"/>
<!-- raised house and verandah -->
<path d="M248 366 L1118 366 L1118 656 L248 656Z" fill="#E6C9A5" stroke="{I}" stroke-width="6"/>{walllines}
<path d="M216 379 L281 236 L1044 236 L1151 379Z" fill="#C4765C" stroke="{I}" stroke-width="7"/>
<path d="M281 236 H1044 L1070 258 H268Z" fill="#DB9A78"/>{rooflines}
<path d="M228 379 H1148" stroke="#684F40" stroke-width="9"/>
<rect x="302" y="430" width="164" height="168" rx="4" fill="#5A7773" stroke="{I}" stroke-width="6"/><path d="M315 443 H454 V586 H315Z" fill="#A7C0AC"/><path d="M347 443 V586 M386 443 V586 M425 443 V586 M315 490 H454 M315 539 H454" fill="none" stroke="#5A7773" stroke-width="5"/>
<rect x="558" y="397" width="190" height="258" fill="#604E44" stroke="{I}" stroke-width="7"/><rect x="576" y="414" width="154" height="241" fill="#806756"/><path d="M653 414 V655 M591 435 H715 M591 502 H715" stroke="#57483E" stroke-width="4"/><circle cx="705" cy="546" r="5" fill="#E2BA71"/>
<rect x="844" y="430" width="171" height="168" rx="4" fill="#5A7773" stroke="{I}" stroke-width="6"/><path d="M855 442 H1004 V585 H855Z" fill="#ABC4AE"/><path d="M893 443 V585 M931 443 V585 M970 443 V585 M855 490 H1004 M855 539 H1004" fill="none" stroke="#5A7773" stroke-width="5"/>
<path d="M216 663 L1149 663 L1189 697 H190Z" fill="#AC7860" stroke="{I}" stroke-width="5"/><path d="M188 698 H1190 L1224 730 H155Z" fill="#C39172" stroke="{I}" stroke-width="4"/><path d="M520 729 H802 L831 774 H489Z" fill="#D7A982" stroke="{I}" stroke-width="4"/><path d="M546 744 H779" stroke="#B28268" stroke-width="3"/>
<!-- veranda roof posts and daily details -->
<path d="M266 377 V662 M1084 377 V662" stroke="#654E40" stroke-width="12"/><path d="M262 379 V662 M1080 379 V662" stroke="#A97C5F" stroke-width="4"/>
<path d="M760 640 L767 598 Q790 591 815 598 L821 640Z" fill="#C36F4E" stroke="{I}" stroke-width="4"/><path d="M779 596 Q777 561 798 548 M792 594 Q806 564 825 568 M790 592 Q768 571 758 577" fill="none" stroke="#5B805F" stroke-width="5"/><ellipse cx="797" cy="552" rx="18" ry="8" fill="#729B6B" transform="rotate(-38 797 552)"/><ellipse cx="824" cy="567" rx="18" ry="8" fill="#729B6B" transform="rotate(-17 824 567)"/><ellipse cx="759" cy="576" rx="18" ry="8" fill="#729B6B" transform="rotate(30 759 576)"/>
<!-- everyday objects and selective wear, original vector details -->
<path d="M344 616 L485 616 L479 640 L349 640Z" fill="#896A54" stroke="{I}" stroke-width="4"/><path d="M358 640 L354 661 M469 640 L473 661" stroke="{I}" stroke-width="6"/><path d="M356 608 H477 Q480 611 479 616 H354Z" fill="#B98D6C" stroke="{I}" stroke-width="3"/>
<ellipse cx="418" cy="608" rx="43" ry="7" fill="#7E8880" stroke="{I}" stroke-width="3"/><path d="M381 608 Q386 624 418 626 Q450 624 455 608Z" fill="#A3ABA0" stroke="{I}" stroke-width="3"/><ellipse cx="418" cy="608" rx="37" ry="5" fill="#D0D4C2"/>
<path d="M974 619 Q971 605 987 598 L1019 598 Q1036 605 1032 619 L1029 646 Q1003 657 977 646Z" fill="#B16F50" stroke="{I}" stroke-width="4"/><ellipse cx="1003" cy="599" rx="18" ry="5" fill="#7D5143"/><path d="M986 619 Q991 624 999 625" fill="none" stroke="#D69B74" stroke-width="3"/>
<path d="M290 626 l18 1 M310 633 l7 -2 M485 569 l20 -1 M497 576 l11 2 M1041 620 l16 1 M809 474 l17 -1" stroke="#B9937B" stroke-width="2" opacity=".7"/>
<path d="M504 381 v24" stroke="#7A6354" stroke-width="3"/><path d="M493 406 Q504 396 515 406 L512 414 H496Z" fill="#DFB96C" stroke="{I}" stroke-width="3"/><circle cx="504" cy="414" r="4" fill="#F6E4B3"/>
<!-- clothes line -->
<path d="M34 304 Q114 335 232 311" fill="none" stroke="#685A4C" stroke-width="3"/><path d="M56 315 L53 391 Q79 403 99 393 L103 325Z" fill="#D89780" stroke="{I}" stroke-width="3"/><path d="M117 329 L115 381 Q141 389 170 381 L170 326Z" fill="#E1C472" stroke="{I}" stroke-width="3"/><path d="M54 309 V323 M100 319 V330 M118 322 V335 M168 320 V334" stroke="#684F40" stroke-width="4"/>
<!-- banana plants -->
<path d="M1402 729 Q1399 517 1410 255 M1438 731 Q1431 479 1455 283" fill="none" stroke="#6D8060" stroke-width="16" stroke-linecap="round"/>{leaves}
<path d="M1330 738 Q1351 678 1393 662 Q1381 709 1372 738 M1460 738 Q1493 664 1532 657 Q1522 710 1510 738" fill="#719B71"/>
<!-- foreground details -->
<path d="M0 823 Q90 776 177 821 Q282 805 373 846 M1200 841 Q1361 788 1600 834" fill="none" stroke="#AC805D" stroke-width="4" opacity=".7"/><path d="M88 830 l12 -18 m8 22 l12 -25 m9 28 l13 -16 M1345 829 l9 -22 m10 21 l8 -27 m9 25 l13 -19" stroke="#71956A" stroke-width="5" stroke-linecap="round"/>
<g transform="translate(34 36)"><rect width="566" height="88" rx="18" fill="#FFF9EC" opacity=".94"/><text x="22" y="35" font-family="Georgia,serif" font-size="25" fill="{I}">A lived-in Bengali courtyard</text><text x="23" y="64" font-family="sans-serif" font-size="15" fill="#62766A">NEW LOOK STUDY · ORIGINAL VECTOR ENVIRONMENT · UNAPPROVED</text></g>
</svg>'''
Path('approvals/environment_designs/friendly_courtyard_early.svg').write_text(svg,encoding='utf8')
