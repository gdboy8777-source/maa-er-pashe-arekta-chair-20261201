"""Original unapproved final-scene composition study, not an animation."""
from pathlib import Path
P='#283B42'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
<defs><linearGradient id="w" x2="0" y2="1"><stop stop-color="#E2D6C0"/><stop offset="1" stop-color="#D1C3AA"/></linearGradient><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#94ABA8"/><stop offset="1" stop-color="#C0C5B4"/></linearGradient></defs>
<rect width="1600" height="900" fill="url(#w)"/><path d="M0 715 Q780 696 1600 717 V900 H0Z" fill="#AB9F8A"/>
<path d="M48 200 h230 M89 210 h180 M221 576 q18 -4 34 1 M799 156 q21 -5 42 0" stroke="#BDAF9A" stroke-width="3" opacity=".45" fill="none"/>
<!-- window and dusk -->
<path d="M1240 104 H1548 V535 H1240Z" fill="#748D84" stroke="{P}" stroke-width="7"/><path d="M1256 121 H1531 V520 H1256Z" fill="url(#sky)"/>
<path d="M1258 400 Q1330 348 1403 385 Q1470 332 1530 371 V520 H1258Z" fill="#829A88"/>
<path d="M1327 122 V519 M1396 122 V519 M1465 122 V519 M1257 243 H1530 M1257 369 H1530" stroke="#546F69" stroke-width="6"/>
<path d="M1260 122 Q1309 164 1293 227 Q1284 253 1260 283Z" fill="#EFE4D0" opacity=".7"/>
<!-- Anwar's portrait, static and in a newly repaired frame -->
<path d="M412 119 H619 V346 H412Z" fill="#8A634F" stroke="{P}" stroke-width="7"/><path d="M426 133 H605 V332 H426Z" fill="#E1D4B7" stroke="#C9AA7A" stroke-width="5"/>
<rect x="440" y="147" width="151" height="172" fill="#A8B7A8"/><path d="M459 305 Q470 257 516 253 Q562 256 576 305Z" fill="#A27F67"/>
<path d="M481 191 Q483 159 516 159 Q551 160 551 192 L548 224 Q545 244 517 250 Q489 244 485 224Z" fill="#B77D5E" stroke="{P}" stroke-width="4"/>
<path d="M482 193 Q478 162 499 157 Q531 146 548 164 Q554 172 551 189 Q527 177 514 178 Q498 181 482 193Z" fill="#34393A" stroke="{P}" stroke-width="4"/>
<path d="M499 219 Q507 214 516 220 Q527 214 535 220 Q526 226 516 222 Q505 226 499 219Z" fill="{P}"/><circle cx="503" cy="201" r="3" fill="{P}"/><circle cx="530" cy="201" r="3" fill="{P}"/>
<!-- shelf and old cup, stable crack and handle -->
<path d="M322 500 H691 V522 H322Z" fill="#8F725A" stroke="{P}" stroke-width="5"/><path d="M346 522 l-12 30 M667 522 l12 30" stroke="#806B59" stroke-width="6"/>
<path d="M517 452 Q549 446 547 467 Q545 483 524 483" fill="none" stroke="{P}" stroke-width="6"/><path d="M463 443 Q493 436 528 443 L523 487 Q493 498 469 487Z" fill="#E8D7B9" stroke="{P}" stroke-width="5"/><ellipse cx="495" cy="444" rx="33" ry="7" fill="#F2E7D3" stroke="{P}" stroke-width="4"/><path d="M508 451 l-5 7 4 6 -5 7" fill="none" stroke="#917867" stroke-width="2"/>
<!-- chairs drawn behind figures; three independent seats -->
<g stroke="{P}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
<path d="M640 553 L628 800 M797 553 L811 800 M641 562 Q718 548 796 562 V650 H640Z M633 668 H808" fill="#A5785D"/><path d="M669 570 V642 M718 566 V642 M767 570 V642" stroke="#D1AA88" stroke-width="4"/>
<path d="M955 551 L943 800 M1114 551 L1127 800 M955 560 Q1032 546 1114 560 V650 H955Z M948 667 H1123" fill="#A5785D"/><path d="M983 569 V643 M1035 565 V643 M1084 569 V643" stroke="#D1AA88" stroke-width="4"/>
<!-- empty companion chair -->
<path d="M1240 573 L1227 802 M1404 573 L1416 802 M1240 580 Q1320 567 1404 580 V666 H1240Z M1232 681 H1412" fill="#9F735A"/><path d="M1268 589 V657 M1320 584 V657 M1373 589 V657" stroke="#D1AA88" stroke-width="4"/>
</g>
<!-- Mitu seated, separately drawn posed limbs -->
<path d="M663 501 Q681 466 721 458 Q765 458 791 501 L808 620 Q779 640 744 641 L658 631Z" fill="#648F89" stroke="{P}" stroke-width="7"/>
<path d="M692 463 Q708 455 720 455 Q741 488 766 501 L783 481 L796 501 Q783 531 764 542 Q725 529 692 494Z" fill="#B95F49"/>
<path d="M668 620 Q712 618 751 633 Q784 639 794 663 L808 720 Q794 733 774 728 L739 670 L681 686 L638 751 Q621 753 613 741 L643 665Z" fill="#D0C5AF" stroke="{P}" stroke-width="6"/>
<path d="M617 740 Q629 739 640 745 L638 759 Q619 765 603 760Z M781 720 Q793 716 807 721 L814 733 Q802 742 781 735Z" fill="{P}"/>
<path d="M692 423 L693 469 Q717 481 739 468 L736 419Z" fill="#BF8B6C" stroke="{P}" stroke-width="6"/>
<path d="M674 348 Q672 296 716 285 Q758 286 772 326 L770 373 Q763 412 732 425 Q701 433 681 407 Q671 392 674 348Z" fill="#BF8B6C" stroke="{P}" stroke-width="6"/>
<path d="M674 353 Q664 305 694 291 Q727 272 754 295 Q774 309 773 340 Q747 333 725 315 Q703 338 674 353Z" fill="#303B3B" stroke="{P}" stroke-width="6"/>
<path d="M691 354 q10 -6 20 -2 M738 351 q9 -4 18 2" stroke="{P}" stroke-width="3" fill="none"/><circle cx="704" cy="364" r="4" fill="{P}"/><circle cx="747" cy="363" r="4" fill="{P}"/><path d="M716 366 q-4 13 4 15 M707 396 q12 4 23 -1" stroke="{P}" stroke-width="3" fill="none"/>
<path d="M665 505 Q647 512 644 533 L650 589 Q654 604 670 607 L716 617 Q725 618 728 609 Q729 601 719 597 L686 583 L693 543 M784 510 Q801 514 807 534 L818 577 Q818 591 804 598 L782 608" fill="#BF8B6C" stroke="{P}" stroke-width="6"/>
<!-- blue cup in Mitu's hands -->
<path d="M765 578 Q793 575 790 591 Q788 605 773 606" fill="none" stroke="{P}" stroke-width="5"/><path d="M718 576 Q744 570 771 576 L767 612 Q745 620 722 612Z" fill="#82AAA6" stroke="{P}" stroke-width="5"/><ellipse cx="744" cy="577" rx="26" ry="7" fill="#C5D4C3" stroke="{P}" stroke-width="4"/>
<path d="M708 599 Q718 592 727 599 L729 610 Q720 616 712 612Z M774 597 Q783 593 788 602 L780 611 L771 610Z" fill="#BF8B6C" stroke="{P}" stroke-width="4"/>
<!-- Amena seated in the blue sari -->
<path d="M974 500 Q992 466 1033 458 Q1077 458 1100 501 L1118 619 Q1085 640 1043 641 L967 631Z" fill="#596F82" stroke="{P}" stroke-width="7"/>
<path d="M996 465 Q1009 457 1024 455 Q1040 489 1070 503 L1091 480 L1105 500 Q1093 533 1071 545 Q1029 529 996 492Z" fill="#B0B8AB"/>
<path d="M966 616 Q1011 621 1058 636 Q1100 647 1105 676 L1115 738 Q1040 755 939 745 L945 674Z" fill="#596F82" stroke="{P}" stroke-width="6"/><path d="M1005 658 Q1014 700 1005 735 M1036 660 Q1047 701 1041 740 M1067 671 Q1072 705 1082 738" stroke="#8A9B9F" stroke-width="3" fill="none"/>
<path d="M943 743 Q956 739 969 744 L968 758 Q949 763 936 758Z M1087 739 Q1100 735 1113 739 L1122 752 Q1108 759 1086 752Z" fill="{P}"/>
<path d="M1008 425 L1009 469 Q1033 481 1054 467 L1050 421Z" fill="#B98667" stroke="{P}" stroke-width="6"/>
<path d="M991 351 Q985 300 1032 288 Q1074 289 1088 330 L1085 373 Q1079 409 1048 423 Q1014 431 997 407 Q988 390 991 351Z" fill="#B98667" stroke="{P}" stroke-width="6"/>
<path d="M990 352 Q984 305 1008 294 Q1038 277 1064 296 Q1087 307 1089 340 Q1065 333 1045 320 Q1022 337 990 352Z" fill="#686F68" stroke="{P}" stroke-width="6"/>
<path d="M1006 355 q9 -5 18 -2 M1052 352 q10 -5 19 2" stroke="{P}" stroke-width="3" fill="none"/><circle cx="1017" cy="364" r="4" fill="{P}"/><circle cx="1061" cy="363" r="4" fill="{P}"/><path d="M1033 365 q-4 13 4 15 M1022 396 q13 7 26 0" stroke="{P}" stroke-width="3" fill="none"/>
<path d="M978 506 Q960 513 959 537 L966 580 Q969 594 984 600 L1024 612 Q1036 613 1038 603 Q1039 596 1029 593 L1000 581 L1005 548 M1094 508 Q1110 515 1116 539 L1120 578 Q1119 595 1105 601 L1071 614" fill="#B98667" stroke="{P}" stroke-width="6"/>
<!-- warm reflection, quiet foreground -->
<path d="M50 823 Q341 798 615 820 M1160 838 Q1350 816 1550 831" fill="none" stroke="#C0B29A" stroke-width="4" opacity=".5"/>
<rect x="35" y="28" width="510" height="72" rx="8" fill="#F4EADD" opacity=".94"/><text x="54" y="59" fill="{P}" font-family="Georgia,serif" font-size="23">An extra chair · closing composition</text><text x="54" y="85" fill="#648079" font-family="sans-serif" font-size="15">Original SVG / static / unapproved and untimed</text>
</svg>'''
Path('approvals/scene_designs').mkdir(parents=True,exist_ok=True)
Path('approvals/scene_designs/closing_chair_early.svg').write_text(svg,encoding='utf8')
print('Closing composition study generated')
