"""Original, unapproved static scene composition exploration, not animation."""
from pathlib import Path
P='#283B42'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
<defs><linearGradient id="wall" x2="0" y2="1"><stop stop-color="#E8DDC8"/><stop offset="1" stop-color="#D8CBB1"/></linearGradient>
<linearGradient id="window" x2="0" y2="1"><stop stop-color="#B5D2CC"/><stop offset="1" stop-color="#D7E0CA"/></linearGradient>
<linearGradient id="steel" x2="1" y2="1"><stop stop-color="#93A7A0"/><stop offset=".5" stop-color="#E0E4D6"/><stop offset="1" stop-color="#839892"/></linearGradient></defs>
<!-- Wall and restrained real-world material details -->
<rect width="1600" height="900" fill="url(#wall)"/><path d="M0 625 H1600 V900 H0Z" fill="#C9B99E"/>
<path d="M65 176 h337 M65 194 h270 M70 418 h315 M117 480 q22 -9 45 0 M409 307 q16 -5 30 2" stroke="#BCAD98" stroke-width="3" opacity=".43" fill="none"/>
<!-- high cupboards and storage, intentionally unbranded -->
<path d="M62 210 H410 V490 H62Z" fill="#988D75" stroke="{P}" stroke-width="6"/><path d="M76 224 H397 V476 H76Z" fill="#B6A68B"/>
<path d="M95 244 H380 V352 H95Z M95 363 H380 V461 H95Z" fill="#D4C5A9" stroke="#766E5E" stroke-width="4"/>
<path d="M236 245 V352 M236 364 V461" stroke="#827765" stroke-width="4"/><circle cx="222" cy="300" r="5" fill="{P}"/><circle cx="250" cy="300" r="5" fill="{P}"/>
<!-- window and outside: three planes -->
<path d="M1075 135 H1516 V497 H1075Z" fill="#758E87" stroke="{P}" stroke-width="7"/><path d="M1092 153 H1499 V480 H1092Z" fill="url(#window)"/>
<path d="M1094 388 Q1154 331 1217 361 Q1286 296 1374 350 Q1458 316 1499 355 V479 H1094Z" fill="#96AF99" opacity=".7"/>
<path d="M1114 186 q46 26 66 83 M1475 192 q-45 34 -56 91" fill="none" stroke="#758F7D" stroke-width="5"/>
<g fill="#8EA990" opacity=".8"><ellipse cx="1124" cy="197" rx="30" ry="14" transform="rotate(23 1124 197)"/><ellipse cx="1168" cy="238" rx="30" ry="14" transform="rotate(31 1168 238)"/><ellipse cx="1455" cy="218" rx="34" ry="14" transform="rotate(-30 1455 218)"/><ellipse cx="1424" cy="258" rx="32" ry="14" transform="rotate(-45 1424 258)"/></g>
<g stroke="#536E69" stroke-width="7"><path d="M1175 154 V480 M1257 154 V480 M1339 154 V480 M1421 154 V480 M1092 244 H1499 M1092 342 H1499 M1092 435 H1499"/></g>
<path d="M1112 157 Q1148 182 1141 225 L1110 284 L1094 260 V157Z" fill="#EEE3CF" opacity=".74"/>
<!-- rack and cooking utensils -->
<path d="M80 550 H397 M104 510 V553 M366 510 V553" stroke="#60776F" stroke-width="8" fill="none"/>
<ellipse cx="150" cy="519" rx="28" ry="55" fill="url(#steel)" stroke="#657B73" stroke-width="4"/><ellipse cx="214" cy="519" rx="28" ry="55" fill="url(#steel)" stroke="#657B73" stroke-width="4"/><ellipse cx="280" cy="519" rx="28" ry="55" fill="url(#steel)" stroke="#657B73" stroke-width="4"/>
<path d="M439 286 v119 M461 286 v93" stroke="#657B73" stroke-width="5"/><ellipse cx="439" cy="422" rx="13" ry="21" fill="url(#steel)" stroke="#657B73" stroke-width="4"/><path d="M451 379 h20 l-3 25 h-14Z" fill="url(#steel)" stroke="#657B73" stroke-width="4"/>
<!-- body of Mitu: torso and hair behind face -->
<path d="M649 397 Q692 361 755 363 Q835 367 874 406 L911 651 H601Z" fill="#648F89" stroke="{P}" stroke-width="7"/>
<path d="M704 372 Q725 360 744 357 Q774 405 812 421 Q837 405 845 380 L869 398 Q856 447 817 465 Q759 454 704 401Z" fill="#B95F49"/>
<path d="M848 382 Q875 396 883 428 L903 633 L872 641 L838 439Z" fill="#B95F49" opacity=".85"/>
<path d="M692 267 Q677 188 719 155 Q762 112 824 137 Q875 151 882 207 Q892 242 878 277 Q857 302 824 302 H718Z" fill="#303B3B" stroke="{P}" stroke-width="7"/>
<ellipse cx="851" cy="242" rx="35" ry="38" fill="#303B3B" stroke="{P}" stroke-width="7"/>
<path d="M746 301 L741 371 Q763 391 798 373 L795 295Z" fill="#BF8B6C" stroke="{P}" stroke-width="7"/>
<path d="M707 203 Q709 149 766 146 Q829 144 852 190 L847 248 Q840 286 805 306 Q761 326 727 300 Q705 284 703 246Z" fill="#BF8B6C" stroke="{P}" stroke-width="7"/>
<path d="M706 208 Q692 152 732 138 Q775 119 820 143 Q845 156 854 191 Q829 187 798 172 Q758 193 706 208Z" fill="#303B3B" stroke="{P}" stroke-width="7"/>
<path d="M730 223 Q743 216 758 221 M799 220 Q815 216 829 223" fill="none" stroke="{P}" stroke-width="5" stroke-linecap="round"/>
<!-- gaze down towards cup -->
<path d="M731 235 Q744 225 758 235 Q746 243 733 239 M800 235 Q813 226 829 235 Q817 243 803 239" fill="#EEE0CE" stroke="{P}" stroke-width="3"/><circle cx="746" cy="240" r="5" fill="{P}"/><circle cx="812" cy="240" r="5" fill="{P}"/>
<path d="M778 236 Q771 258 780 264 L789 264" stroke="#9B6B56" stroke-width="4" fill="none"/><path d="M760 282 Q777 278 793 282" fill="none" stroke="{P}" stroke-width="5" stroke-linecap="round"/>
<!-- rear arm and cloth -->
<path d="M652 413 Q629 420 621 449 L600 530 Q601 552 632 568 L697 604 Q709 611 719 601 Q725 591 714 582 L655 540 L676 478" fill="#BF8B6C" stroke="{P}" stroke-width="7" stroke-linejoin="round"/>
<path d="M653 403 Q635 408 625 430 L610 476 L660 490 L687 438 L683 405Z" fill="#648F89" stroke="{P}" stroke-width="7"/>
<path d="M861 414 Q885 425 893 459 L906 532 Q902 553 882 570 L831 611 Q820 618 810 607 Q805 598 815 588 L855 541 L837 480" fill="#BF8B6C" stroke="{P}" stroke-width="7" stroke-linejoin="round"/>
<path d="M859 403 Q879 409 888 429 L900 478 L857 489 L832 433 L833 403Z" fill="#648F89" stroke="{P}" stroke-width="7"/>
<!-- counter behind foreground sink -->
<path d="M0 651 H1600 V900 H0Z" fill="#AFA28D"/><path d="M0 635 H1600 V670 H0Z" fill="#697D74" stroke="{P}" stroke-width="5"/>
<path d="M0 670 H1600 V681 H0Z" fill="#D6C8AF"/><path d="M450 681 V900 M942 681 V900 M1270 681 V900" stroke="#857F6D" stroke-width="5"/>
<path d="M490 695 H894 V879 H490Z M975 695 H1235 V879 H975Z" fill="#BBAE96" stroke="#8E8774" stroke-width="4"/><path d="M688 696 V878 M1105 696 V878" stroke="#8E8774" stroke-width="4"/>
<circle cx="677" cy="775" r="5" fill="{P}"/><circle cx="700" cy="775" r="5" fill="{P}"/><circle cx="1095" cy="775" r="5" fill="{P}"/><circle cx="1116" cy="775" r="5" fill="{P}"/>
<!-- sink and faucet -->
<path d="M542 640 Q610 612 923 636 L909 666 Q707 692 551 663Z" fill="#A7B6AD" stroke="{P}" stroke-width="5"/><ellipse cx="736" cy="651" rx="147" ry="20" fill="#647A75"/>
<path d="M933 632 V555 Q933 531 953 531 Q973 531 973 554" fill="none" stroke="#637C74" stroke-width="11" stroke-linecap="round"/><path d="M970 555 v11" stroke="#637C74" stroke-width="9" stroke-linecap="round"/>
<!-- old cup: glaze, fixed crack, handle, cloth and precise hands -->
<path d="M800 580 Q848 572 844 602 Q842 628 811 625" fill="none" stroke="{P}" stroke-width="9"/><path d="M800 580 Q846 576 837 605 Q834 617 815 618" fill="none" stroke="#D9C5A1" stroke-width="5"/>
<path d="M703 567 Q755 554 816 567 L807 621 Q759 638 713 621Z" fill="#E8D7B9" stroke="{P}" stroke-width="7"/><ellipse cx="759" cy="568" rx="56" ry="12" fill="#EEE5D2" stroke="{P}" stroke-width="6"/>
<path d="M783 576 l-8 11 5 8 -8 11 5 6" fill="none" stroke="#8C7464" stroke-width="3"/>
<path d="M690 580 Q706 568 720 576 L730 586 Q724 600 709 607 Q694 609 685 598Z" fill="#D2C6AF" stroke="{P}" stroke-width="5"/>
<path d="M688 586 Q700 578 710 580 M694 592 Q705 585 715 588" fill="none" stroke="#A79A85" stroke-width="2"/>
<path d="M815 595 Q827 588 837 598 Q838 608 824 615 L809 617" fill="#BF8B6C" stroke="{P}" stroke-width="5"/>
<path d="M807 603 q6 -4 12 -4 M809 609 q6 -4 12 -4" fill="none" stroke="#9C6A55" stroke-width="2"/>
<!-- lived-in foreground and soft accents -->
<path d="M1310 631 q3 -58 18 -69 h35 q14 14 17 69Z" fill="#9AABA1" stroke="{P}" stroke-width="5"/><ellipse cx="1345" cy="563" rx="22" ry="5" fill="#D9E2D5" stroke="#6A8077" stroke-width="3"/>
<path d="M130 811 q32 -9 68 0 M1012 811 h54" fill="none" stroke="#CFC1AA" stroke-width="4" opacity=".7"/>
<rect x="35" y="30" width="480" height="75" rx="8" fill="#F4EADD" opacity=".95"/><text x="54" y="61" fill="{P}" font-family="Georgia,serif" font-size="23">Opening kitchen · composition study</text><text x="54" y="87" fill="#648079" font-family="sans-serif" font-size="15">Original SVG / static / unapproved and untimed</text>
</svg>'''
Path('approvals/scene_designs').mkdir(parents=True,exist_ok=True)
Path('approvals/scene_designs/opening_kitchen_early.svg').write_text(svg,encoding='utf8')
print('Opening composition study generated')
