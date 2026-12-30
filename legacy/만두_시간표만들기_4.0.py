# -*- coding: utf-8 -*-
"""만두 시간표만들기 4.0 — 두 학기·이동수업 자동 배치·학생 개인 시간표.
기반 프로그램 제작자: 만두파파 (유튜브 「만두파파」).
사용자가 제공한 시간표 2.0 엔진과 제작자·라이선스 고지를 보존한 개발용 소스.
"""

LEGACY_SOURCE = 'c%1CLYjaaqwkZ1DzhbqhE-y7g*ap&x&vx%}zy#lRFxxgsryXByVauR{EV(6_M|-==5J5S??3e@xlNj1`NHE#XX#obzX|qoi{eAz4^fybczCYoP*L<zDB%5^3y;ZlaD#6lP^F7BLuQ?ujynVme=ZzM|viZ}U-c)&f-<$ZPB^Ha-9?aKnEY$BTdG%|{Th+?;jb(iF`Tebps@IWh^M07U>1|b)Yt`lYmk+)AR|~Z#8-A@?-TriKdvU4$VAiWIep0_PA5XT_SC;E{Z`AKDbb8$E_WV5j=lS*JmF-WKYa8?4-)86SSAUzm9&c&k)@q;J^iEA>b7S82r|Y%rH)%|ZbG6IswfWiFy=CwHY<{e8z9g@=mlk2j_qV_J*n@`ZcQ*ZZ)A_Nf)KGRJQ%;}CWs;c-8E>!0PkZvGvw3<Hho)c%-uB|d+O@gbwfo5yo}PE&aQ)Uoy|V1pA6%-h+>q9{7gxO6;(TX|2cOA{<uir6w{OCm%uagQe5sty<-AGgB3<(GQxlUHy~1QBKY8&&&MOqlg+i{>)%8}g{ZR6aUmiN-owzud9m~AY)%8ZQy*=4sH>vj_72byw>_c+$VoOW?<;~jX%ih-0wR+`Ir?>s@8}Qew-?~|UQ1O1a`Wbw^QNIE^a`#I8*>Y{=8-93st-ez6>MILdk7w!0*5m5dlTCOsTffU?wr}68JzVGFG;LUwrwdTit9^H+c5U_5bEsawwgy!n!Un_7JL|PiZ`bFR>bI_V+e?-0+YjO4-7DBBbW{KKPQu&%a-KGkM-A1WhF5zwTfeoI@aoI=>WdYgtcL)yw3yI+R;%?FOWxMT9KzSu^X2-B+X<NV0*;!0`rDtps6B!D_dOiPwPha4tLFeLTh+yQLa)UaH|p2!cs#WFor*_*yJ~HJ3xaw5>&^O?H@(`E*{#PfeFVB^vjX>C?QsPc@Lb26aoDm~&znum|82tiZTAne-^O7%U`Q*A@M3POI%}4LR~?4z0o2y2@Wfe50O<PV@8K-rHo-_eZpJ_Pmh>L6a(?~RRXBtD+i?M}A>{0@J;24QJ^0u&&*b%9{SF2hEC;Jzt>2&Zf5|`h!>ZsgpHy%{E0+if&?En(T8<{W=51en3QG;Ufm;Fd{I-H?ynTBq;kC+)VeEMJ>n}E1b&<~>)$ZN#PyW*MV79)~t3O_cMc7)Oef2yV47~c&WdH=<S=rjN3a&QqKLE(~%}u~yi05jL=K;JE9>WeChQ->Gb=4_M2ABVMhgyDyE7;Qd%0_(&4=4@a>I(4Vk~*9Oez101PgV#RXp!J_`v5O6BH7(IY!CE*d8xL#fvd;ov3_S(b%zl7WF7v6?tJ(Le_-$6@A@p(^^dp9@QzNEvVc$OpWNU6Xco4~<BoAA(5qLktN;Wq)>hyM)~;-9f3i_~c1a!o+Jn3GXZI6W5Fr5oi;fNy|8~tk+Wv>5Z^V&iv}7kH0lRsnizW4SVk%e8P8JKJnNkUejC#y}a@kYKsd6^g($X@P8TUrdWJb@XikaU{Ws8}y)MR?}Z2EMj<i{DuX2-qLfWgb<q7NMan2Z+-zt7}b6W-Buu9T5d_$g+}Q^maJ?ePGw1MbFcVBAO`dUYQ52=M&s)?bzYqVCtfSckKUXP#P^$kI@~E^j!Wp2&FPg`!7avU$&MWt<M3wh~&$FAB5McSi2`RgijXT#rjWFcEkD$#I}ysnTR-)W?qEUbf^NFXS^LYTo%mSq&>VOCB<;E-V!c*>Bwj6fn0Go-bm8Po6Sv>-1WI0^%T(|GkjS`_gvY+Z!Bf>xX#&V4<XlB@OXAK?F)jBQy$lhKRz-3oKV#-2{ZDi!aqH8!(p65A&^|E`D0#DeDcZ22hfm%%#h)ffHU=m)Cken?KOeYF1EyakPAKGE>q|`DYRekL7a7sZyqRpd<M%ukhQ23-9}F3ANy`fJ~nalSG)Havu>MGbymjZ5Ix-Iio6-$1=sD8OUTYn=kvi(eZ39(`CwW)nYnZ%6NkpOXbW&&xLH+hlAbH0u8282sEh_O)-_4NN4k@l+1FEH(tzSexFH|rY3Q&ejLvN?<SmTpdpKu+TA6!iGX>&*+AMy2Zv}9@&<_8aSNA$NZzafpM;zF$$dFR2yK80pm^;YX!N^PT8}#~5lPiPyYC_Eck2qlMD;5qP>X<Z7MF>{(t0;K_AM=Yyq@~)Sr4}0Toy2hpi?z|ps)37E7&lM1TfL|<)?~t?;&b+Z(VpGnhI<Rpt~wCGS!Xxy($hCh$J9Ym|E>&)vMp$K-z9V9q4oIk86O*6*K#ZZodbP8g9@;VQeawDGjSV7->;sg#tY-ID@XA^aBmHCoO1mSUn<zGH+nH7heJ;APV-=4+C0^79HeF6*L7HOP4cc;JwxFqW)$-EuSf7(%4oDVD$-TH<!zdmVscE)F}lDkp^NimK`l8yu*d5d^uBWQPl-mz<-lt+=9j!QX*GKkEPBRif2z13TLGV<C0`4T}}!PQW#+}1v{I`wb&G`rRBsx|2qTS@1~A-zl#8{ql^^OHQwtP80_soj+N+n_sOAS{R5^AmU`6l)Zt^@$B*~);rnJHk}iL8fXc@3z?%y7N0nM-fjHQ!^K>>VU)Ps6k)R_(boYi}C}5W8RBt`ssNG#9vJPBMz4{W+0w9S?+n3f*%wpni@yCY;dXDrCLC52<X?tmA2nQ;e&zt5!&cs@d^bQ{G>+XHG2WLJ^hu@Fcee*ee1hPad0aM4L?z}~Oa~s&N&;g+1`spIBJ7B5pMPOOh*6SZ#!s)`$VK7@yp5i(G1X=lYIQ~$)f;1Aivxn6LN-FicYaUeD{s>rI=#OPfu31}9lU4_gB_&3Yi@+DcGhl;nqdY)gf&C<|?z@M;8$+2(ux@Ic(Eqo0EEyTM1csnjjMx=8#&avgV}6BF)zbaiH%r13!p~b*YS*hUc4X5KkIDR?0$|~_^&q`Z#^MQCZZmK|?AupY5WnL1R~B)}-Q`{<>GSgy3%n5nug?M8pxmUEg!crwePF(!ahNzS6O8oB_4?8!;594TUtT9s4d&x1W}Mh^5iF3m_ke4yt*p|tU#t>q%596>RbQE_S63M<@4{GU1vMztuC3Ruy?_P8=>w+?G8oA%G*6&7M2&c^njx`pDXs~>MW*~I$are_)ZzRrHc@|crGB?U{5L=jE<Fg*Up^Gj;?ZJp;3uP2UsXr2fupocV6OI^HU*e+_)}XVD5&4RA^qaAB8#=Iq#}5j@WLmgVg|JJs0wm}`HhQJ`|dCJ?G{4%ovn>^YxNk!5+t>L4anmv5ZC)CEnfkEq8+(a#XX|IUtNGRrk7>ig<Unt3e^hIPHQo^Cl*$4vuo8y&>gJ_D-5_q!anY-(n(IB_9mXtGB)hj(={M>)Pj^sxQA775B0ySZ-2hJU8$mE@L*o#?%Ki<BZ9yQsNdOuqP5C%K_x6~g=VFt_vH$(ex0)F0*kPzz*mWW$`4KkppC|dvr)AyRTob+RaWY&4?pBd`ZDe(8)gwm>Vsw$A9;cwDplRBy;8bs-gOjJ@7;+fv^2S)wIoYdfybo|Tcssj^a_cA+^}Ln?%%-i!+7FJZ&+9~(i_1lo;XZkL!6+;y%BJHS%n`Xw64?#imnaE2fv=e&TMM_^}C1gRKeMo8y<0@_Q4aiq)di{_Q2v3lX|miMnJR!h&p2j3vX5dL2NK>L<kk#2Fx5}o}kw1)*50fLTFYs;+ILufWY==qAx(y?IO5`+e;g@$BRJT4gLcVA>>+r{Jr2tI(sl~l;hWl`860#w0M@x2IKkT8tu;Ac{*s9muhqKsJ_HQF)S5Wd%%joCr^<#Mx73Aset#090Hzv?FsV8K<{v8h`Yw+6_Ql@pR-bzM(}x6j}Dr~cCAwgvIiYb1`op0X6&S7u<>;?R{;3TS!}}1ghf#52p?Aqu81gKyN^edmk5Tm^?06-`lebXwc%P3r2%i9hAfC72shBt_RTq9z(8Pfh4Mx$PXEBZA>>Q_ZV-jeWRQ`BlPOZ}tLOhx_WRyB(dV5z08bT{>%ZGO1V5P#e)atL)WnI4{@a5`s3LN<{)xe(ae~Ok19Hh3BEzlfCAWwuQ{a#QrS)pKMKI+R5e8WeXfaDj)G8ZHzfjU5XamNp{?%;l!2)9kdpLH3BgC25jH$tiIgqgOrHoSfHzByFdb_iPOFhhAkuW}45e9gKwtlWs`(~ZEVi0g~4*><^@sje$L42gJ|GMUSbaOTvx9$zs|8xat)(D+}xp_Hv*d&4r(DQ4n2AFZ2BQ5<WdXA?C`%exW?nxc*AL>0!!bL0+I7H8~yG_*l5Z*_nZ@#hhY@SaL?WlQncR@}8F062<_Vz&0N^Na}>i)P*YH0y6fuWNwljQ4QVZ3}kUCek#LB<2&5tWvG+!R(&r^EB#DHKlUGI6RaM@7of{gf|DDQaErjLwj^-}{#`sr9(a1pef?f!G8)1_;OVhoC)pez-6Jr|Kei^Um>;o*X`GPs^D24o;vwPCkkWkB%Z0faB;L*mpRWo+_D<`t%;xMp1@kuOFIyyRUnYk<2XZp1t%mm&szGTsSo~p77GAN;x{&dTC(wQ3v4cxZKydE%|{x64gk&rDd3=sn~H66GvJs928tHt(vi5f$7&05*rjBK>&KfAixI(j$tAScCb6*fuB?WRVa>6?VW+IBYk~1?KquFt;Mx*yyB+R;DTd@qXNWs`}PvjW0VY;2=KLzI`P$;TmQL1jcd(kn9pz!qSFD3Y{XSSOaJR8l0qUUk6!}!lR!~Z$`CHPc@uiydT~WAAV`?Si>8~%SmL4(y%qVx3(3xR)`_;>t8P77R}*;fahUx5OZnAvSyATa36b!<6^`yqxjb3w+`oUUa6XTkljQHp$!r0p@Tq<^S{Td7W2HU>LVKqYUY(Yf;8=+;JYM&kDNy1e9AyM0gP9D<kHuP!^c?Lz**65ZwC}y1fz-R*zex@ClB(vH9c||AvHk&FM&7qKcs+3P_#nJKpx?rS)Vuvh2t$`Mr822p-Z|N;G%CnZJlWW)eg-1Ig9kKfV2N%mi73+YZcoop@9}q1hoKE@c{=vn*i6e{Pxrv#W2yK12Y%f%fR88A7yR~wH<8WzZvvGsB}XTxQlqH!^5Y&LuJ(AGw7W{%N|5d=WhZp{Wff2O+%kX-QKHNLqyDU_uXCzP^*c9&f7!mg3hNhdIodlgNb^29)Y}jAsOND1@gq2vH`-bThx$*Xj`sH9wDDr1<wW;D&+(zuJN?J;5#7Jgc%*}n5Cv=%91UOq;N?(pD${A}Z640mpWQ^FT)T7!L=PB^U%R|&C<|+wVbl+yg}7W6mCA)lQX0c1WX9ATk=*>)!-Lg21z6EHa{$bYOFEe@pGjseWJ~3ec^OyjPXY<bms9Cn_FTrF%#KM10A|jh;0<v;!23VAr0foW%p)KAU^Yn#1&|;W(ztb1Dd2$3Sggpk6V3ezO}u`031oCwiHaOrK!GTl5q#qS%EgP;y+L*imLKm9aD?<Yb73?ySqAcTaWd0WEEb9h@4a+xiob{N$Z#{%%>=9o-E(yTZ0F0do$g6kQA^KMiSsZNr_9+*F`vo780Avs{cIl4wjbl?2ReW;18SJcrAy^h21nS11BwUgCy^qa;7i105jGs!f;Lre$z$EekM#94tCTLD=7Dy3zOHrz&fAfMY3A+z{yys`y$%iKolF^TUk(HIYuY%EDWN8QqQCd}P|rZ1^LVKF!?{8!a||FfmucFrsd$D8Lz(cj{k9A3ZEbCGL7G5tVYG2#p#N~s;9%-sPWB9Zkm~CN-lgYAs`vQO{(*P9@%Wpq=gUX#q|>>&69|$Cp3ao5Z3Ha!vo7z=Uz*Z;yq<x9{sHLZz3#r=BPlqd-S74ckt!Gw#UHEgX=lR)-Jt{abZZ0~V8Z~dr|;gi%HSLBoX^wJn{?`8F*ELC%kj9|ThxgOt^?A;b9mJ70CgOCD_CDI#NbeGUtg;G@KEo22585#`E)K9m}D3zWXSO_E`ZZ}Hk->KCP;W~@rDOo5QHp2U!ibzYLbvc2saSa*me2`qYF~oj5c$H^O<5QLsnI($zrxp%$6_u7V@<3t4N>$3Wgfymp6gOB8Cb0qlKjq1#3kThLX=6)a$n@=7#7R3aYoUF;+7%5qkAp*tw8S`*EfA_zJcoeCXqObsrgtWSe0|dLM}$&Gs4WCs)b}`9*E@V5WRRRt+Qt08s<Hho_22k`(O5@m?8DciTbupO5w1J$?P}g9r(SxG!~LptpaZcj$xEVGtz-bzd3SQ+ND0IS>Q<Lk<Dyp+6veS=0u`BinpFT^>D?Vj9U1m&N-y0RJwKy%OH(VtO>w^;TQ5&1^mId1oUYfr$SSz4>UN{?W${Yv8l#4GZI1nX3(^fJnxPm97E#{1k=wRiUmzZfQLA^*O$f{^UOVN8qCv4!!d@x#Cpbx6c3RT;WtYXY&;L)%i17K)uA!I7^Dk+GHu0$xQlcT_Q14117`%xSUo9`2>2Sd4>#5aEntJv>7-kh(q1BCWq*oUj|x}DR;rl6W&-lGf~JhAx@UyP1#pWQEC!6sT6JgSmCrU!*{r&rWOOc*?cj}!3WDb?948f|G+NRJvfWVm23O)D>pdQJ#=y~HPrK)A>#P^Pk_|X-52ZhV)duXbT>#U<)b~_gS~I}_0S9EB+;<plW!30r3}z$yA%t0cv4sp0O_fI?~&X_S$8``Ok;`Q^kOHE|N40U`^Tv*x{&ge3L9i_R7xx|POko^zCBvSVW0@qr)W9W7QBwbxV|CURo@Z$P+7FH90zGfG4Sc~R4G-?Tqv{Elf%J}$EK}iL+-*am5W?3;pwmO8GjnT%*10YE${UX44nkbM+lFkt5ODcp!az1P%k`(r@ikSe;1AuZUabNhmQfr2a?VZie!WQkS);)`SI-OsbVHIRUUs61h0Il0JPUYxtJX9e{T@kiT$D);A@HP+e;|ivrG(2y0rmhhOBN8(zjl$iXs%XiYS7SMIuT0B;W){5ddH&e=b`r<dZNPF@o@8Cq5WD)_?ru(9t(>JKAIMoeTH&_Z$bY6Q+t)$YMjPp(+fPG?Si4X+yVIsXSJgDq~T$LW)_ZgA2ogIR<%F6A2O%<2DVII@uDPKzvPt*qL;RTcFp_TQQ?oKNdKUAtum_C23XjGkLa4>5^F{JYq^qUC{Vs4lpD<$svPsYHEBuQ^b<4*nywMbWnYS9yS6Nu@^x;d+<az+J5+LNE?AAPYS^XdI)e+`(_1ob#Ux_F_i_PSAV>$P3u;-o>XcNP*UWZ8(^1if*|~E|9d^Dqusp&$FUFiF)+}3M2YC69k5&TI=G=u&o|dMcp0;T#tVq8`AV6TRcJTPrC9OV&UJl&&#jF)x#f(@aVN7QX2AF=-%K1%A|5uFu)T15JXUJW8S_9=zkPZe(2iLYF(9K0r>eS0hJq|7-!SGNe7Cs9jDV~csRjkrWG1qJ-;0IQMP!^NGsRIr_z16LZFdR;%2eUhe@A<xbD1szTz$~rIoZo*ZtL~R9ZUB|_*L&-?cq(-|G>FMWJzaTS-4R{xW?D+SUL~6k+YXzMPD>kFOf-jl~j6de*k#-IU9LY>W|m8Io%Sq%&!G}gee9DRKHx6dw$YQnH7clkC%WJDE@f?_@#N^mCOQL?66vdFi)H-jHYv`$<eatstB-ATSdT~@Wyk6bXl!*JiZfWX*UP;dC^Lf>3k|zNbr|4SwuI)iUIFS1R>^}FF4co`Qk3^hNV4kuji{4_o;_*?-y3t{oDpYYVAdZ4UTY^I!Wuws#}yV5YR~dQ(YB1Lbfyx?gdk}sXVLjjD8O_H-S05-92>p7^xW#_n$mI1hZ;a>xT^h-N{^V6@<Fo9op+Xex&C&(w??PHG}$<*KV=;v|_$*y4(l#V3BxX_L{|t!)ob9ECRvi$m6l$Y2C)m{%Kuuh9P{!o2H^O3}dcv!h_H~F;pmS+{Q31rZle0Bw7eM1$eqatb}dib3y>fhp-JDtcr^glsPsHk9ZIFJ-5y_yf9&X+F)|fMQ5^oeCFR|n*TPfJDZ8&F_|iz5!yqT3biOgw#isAHI^+}YzO__$5$fj_3LY7&3|dF_U%i&bw_hG0@K=pMkcoL_PRn`e1{^9WiDh06RbT0bU|KD!8V`-0ePr0VkO4-%Fd2&@VN-zz~5tp?c$Q4DSwPj`D0;I{ypA_i@j_So+;8eU(Dkj#lkWUE2xN2T3uK*<U+7<bnP0QBFmY01dQz=sqv$4yyWCXnfXqQs^95TCH(8BQfRN8N|EZA3~dQj-}+umjy*QpRrUkg+)RAREccN8;t5o{vsrt*>N=_5Fu#5QCl3wVzPl1<+XxhZp>4mM!TZmm@Lr`{p`1cp-@adY!zdGup^gjH3BdQHPi1nzLMM~Sk(QyJ?!(9MrUW^OzV5fl<kT{>^>f)$ne4Ee^bj=zacV)|uw^o6Q-(NXo6$m?51>!FP>R_Nq=2H=t{}<<?7&MF6RQ$5Swr%9Ye8RdGnG=aINJN0o+GIvJwx5SeS?iA;w-8-YJK3|zY2Tw`F+oCfAw7aodC_%ug-%+gCp6VU#(RZwy#w|(wVE@-hjcxq3v@WZ+1p`VOd8{)Lq;K8Xw*#hc0%F;!4QZ96r|DcjPdL{;9#f{-HrKB70mV-i+t`0q>bi-N-s<mkl2r3Nm-wSD(UQ7icfowACj==xly+s$5ba_^49<avd*$sIGxk++1rm>X4Ij8m}OUo|Uf+Z>AsvHu%Q&;=`7}L|DcO?gDS`2k7EPy9*NW-FX>=&o{JkkwOdoL297?{qWTHc&%u&{CK?;Se)7)*>-B<V}iaHWQA0F@Uim9`nKXLQ(^*1wG_{8lJO|HnZ;X3l1#nb*MIoed_4Hdj=PEBL{Js=-9v%*PA}-pMLolmxEP#UUo1OY%@g6XTjfY!qWilS8%eLpPN9dx@U%YJB|eex?-UWGgeS+<H#bhi*Fxb;E{B?miwO_dvut5(W~7A=&fv+n|Bs%-L#e|(eKgPE5$MGAXas=Z2QY4Zm5C<bdSe^-V!nE=UGw6dF!EMJBdv+n)5XHnWC^~=!0{`PaQHWUu8<vrzoUh7nPMvrviopvAL=s)PWJWa@o`5e%1jI7b-KU>vNb@y^6`U*Go~e)ce9p;0fUoyA7aa3MZq+xzT+dv{Q4zAQY*43zOy#6qpeQ0R;u@S9cVhKI;jGHA<A~CcLw@Tp0L3^%88M|3S>OSqY2r$guEw&?XEujEvC=Izo*irY^im|!4O3EAECXLh?_@x-|HQu`(cI_z42-uglxzN!J%F>tgWZjP7Ak)6Nj%~;zLC_1b@ygsp(VqdJSycF6}r4t>Hx#Wy-I`;KnPd?EQE=zIadLwM1o^y%or5NV|kCAPdCQAc*5=K1=@t7$$VpM613|l4}7vx36#3zg<9a5U`z?5^PmJOK1mF$E4HS+C=LTKrg%}CkA^?9_dfL-95;r45_v@`k&wax~Jzv>iwSHca9;?d&m*PTa|v1RIf;*?=F!w@waQ@8`av$V_w%Yc(LKNqyO`@7u>$V@Vb)&ZEf7Xs%otS2~f1~w0t(PWI{`(cVy0kgL}B%0xUaPUJP}=L;Sf=xPRoM?ZVlk8MgxWYw2nI$`UCZXw`i~@7bFQ{b|`AXj6=SmdMRpT&-Nf4<zVYG)NbRalnF?fm^uy4bTOmLEIV6)h3^U+5xJ>dsvh|9GZab$jLt9(oL_8+-w$KdVjsumOO+%@P-5k{$FpklW#N}$G_g{hy#}~_aC^ah+8;<f$5X3Nvx|jG`g%knMExJ8yyh_AW#6-NZfvUhk6EjyHkBV?<tB{7$1*ydLVqq&S%nR;p-v%o-Y(9(mD9mj+f9ekemwn)9|ySt!*aIjG-dZRt%;XGwsD-qA|P47*954w;O{g165Z1AUFK$o)3sx#6V&LQgZMRRw)C|UM!XQD-c6@h`PJXs5~u9fy|(alOMA#o-3S>jcA)7H4_}YcwKfUL;SviHr`v7Ma-Bw_0+7<1s>8k1J7i{)>GB69)F+)&m`P5&MDZ;9`Eg>(GhaX<7tqCGNqE+L^?lurcg{x7C;Ct(f+rQSeMD9gcXTs{BV+N6z?fET22l3lRK3HNB~*~6;VQl=EgFByC<^w%vh>)Halrv6f?POW;`YOCU|}Tdrz0ptrXvwlK2d-hfuZM>AlgGXt5yi@Ui~h!vclYG<^ceggspWxp>6P{R234nm-y}#6y=Z9xtQ2G`bIh_vpT&8w$<cZ-=fA&=}&O8T<I+4IEoXTiiZ`n!61HrbPItFW$x5Q^wN%!B@`@@z*$!%4_!nklU`pMp!Qu1S97BdeyU-1HfsA6zZfK{<wi;1LFr?JwI5#RmEeT2*S7-kY^Xs;EtBl=%TXB)Ex-#{To5x=KvNYSCea+F9U7+LkAB|kIFs;`hfWLPgiQ+ZYoQ)sB>WoE4Q}^pTt90<2iPqt}GdM1E3w~!h=?^=+^i6($?d7GlszFav2VG6SGJyEsD@Kl2DdcRZI3+ivfqfeRETylgPaQIa#Zbt9ywTn=pk~<hc|FF71Bl-YL+)0<9qxy}h9Z6awm)jJtljvVB`SW9Z2&p_5_lMTO=RIQcP0`>yRW*~)-jHzM0!`wLBv2jrfj7`!AZUVTZ7FIwsne8g;gg1jd(ok2PgZ#g>9qh<Hh+x`86Ll)(0H&m~~rg#T!QupQzVNi1*5?<&4u;BS<dvR6nLAa^x?=z{<VivY6oA$|I$-cd3U$|wLMWXOHH<l4xx0e>TKU$VuCC{8?c8B<G6}>3v{^B!WhA2`EHMICWdchJ~Re=g<?5M3|6@VzY7S95P)KOQdB>NlV$5L@rEh-P3Vri5pWJG>6!w(ZwAkNxakWH{6Y#R$I_yeyy&t^aX7RdnbJA-?ag!P#y*~SLvQ1U8{l2+ZW?ObwNW0BVhvOW!5WMW%nlzPt825^n8PpYe3T!hj93q`bsou-R`IL-7lUFV)dJJ{h7UNC-%j{(*I#ty`1BJVzTG$OUT#$o!QHKAF-a$#>lIvX(PJ5!Lj3Bhv1P=6$7#u2qra5@?c?i^M*hl5bv5OhdQckUqrsfH`ATF;{m!ziuxsNDzjnLbtW`7-Pr$ll&)-1{f5J+tqvu#Jvd^TBdqvKI~~dA=mP-EM&zOK?iz>A33=<mMyS1&$AG0@k#xG~l_4-6IGkMMsdWI_Q+x2qyBd29Afc9IJ1x(NzpvRMMzOBxu}F;GC$20BdrPoAKE6=^0jw#LUSMJOV#sVkM(`;GRQE#F9#=pQu8^)P#=WgU0|Z2!q5e*c1$uD$e{o7OWazCmPlSau%xVvJ0Vg!o@Yy#tKM|c;&}qf4wywCR#GTneZ@eYT0;@>vJ(1n($_gw<8EtrKyRDbn&7;YABVX5qb4o;$orpnEh+Wmg#<lyq^|dc6zN$b6S;ay(U5A`6`y8M5;8kL0S_*GDr30=_pP%qC|+`hgX}s7t6Nn_&7?aurL9BeE96hj5i&5w%}yNXBdw0JE0v#wD@rUtSdy-puG`$#bd_doTHfmYvb*O|6e^<rv?XS?+2c0*HlZBOidZX-2(1VjpQ=tGP%_GO!o8{DbC+5CWItprTRdYnD{%|QDEgrH9-oRHsYKYE9e4*`m3kQ=;+pN_yxWb4xl(1r=AK)X?jPgLYLQu_<)B+KSTT1W-ox;#Y_2LP$T>IbG!DO3;D*2*JNzoub?|_r<~0cQ{_TAo%8A6Qo=(q%`9DQu7dGK!~}+g3hS<MeU5E)DC`E-lo(Ga>d4FXSI;|MJwE_tlpv;8Q_Y<$qM@?)Pq<QqAb2#xXpVqy02ycUGQ>F2z4j5A0mxdZTy_E`m{0NjL&-7@j}Qxm1MT!gJPeNJkXjnKpX6Og(S@%Mw53$;YPYb4BR444bV=RA=>_v0_E!KfuA{#gyQgSjNt?0OKVR3E-!z!O?L<gQGYma^2{QB|wdo}wSsVG<gCI2=LZuo$J%0eXG5eI+nyok6(2Rq|!le&3EB(tuf#M`iBeFsj0xJ0qqN3xiHvZY>U>D-k4G#fu(KQ_GNvq_}F}F&H%<pK!f#Uyd@e!l<p!s%9pY03{SZVX56@?M$vBHWorXkcrbOqZGHDG%ODs5mDyUrhgKL@+cAG9ip!XZ2nOI>(QFPSwZ(z(2;ltR{|Xhp;ADTSlGF7#}~nMST~KE)I$a$Q8V5n7n(4php*U^;P)6M*4RW7Rejy;j%>{QvqrNC&F@sOBfrT_D&_p6WWp&*H&LM7og+TxZ2QBkuJ)f3z?$IaSW2#?zzOT(*1>z~Vw?%)Z0YH+blO$re`nDp8%WwP)mK!cNG_uF<~c#XAt|h7I~pNP&ceK&5LowAi@3;%(oWBWw6C{|JL@;k#sY)ruz0y@$o{SYlvib7Q0FVkUJeR~S7DvYa3`V{>8XWQ3)G2@4XqXt`r<aGd-5bum6*7ijcZ3?Nu_p^uEPdznwfN)ON1u9FHCvoFvobmR9=O_eUDu&I)oNPfIfN_Zg*jraW5?r-0n^Hj)G;n!s8?_hYTxMfiRn}JsEqDa7~MtpI?D84HaLo-4)OHliSFTn0sEK3Ha4wj-*C=vj5;CB?=N;KEaBs@nSNmont%BCh34xu5NAfAsftO%BNB*g~wN^Rx)unvt0q;Nm5Aqa`t;h1cBY^2l6(xJ}c?wf66I+G^S<3oAC0kM&U2j7^a$420Q+U+!M1mQxiv<-;xfJW2!Vrs%~X9IPtPQ^)uF<uxhjhGIRO?w}HrlD`Hed<TlKBa57zh>=ru2&i@6w&U{V$`5rByzYwFr$55M;tip2JcVNd#k0rY|-eSb8stEVS+bebNn#oUv+tB<61M-C44Q66VY_wDjXz8%lcnU(6YYdTElv}w96wnq;@K#88~FI<tkqRL)3-`=Jh@mJp^TcVXgF-Oi_AwB^sDs1phcZHX`<{%(f_p^cJCBC4uUO12bAdTqSsgm7Il;S&DXTQjHXY)#5RL!HpphKs}?^VW*08u`JWUHUbW`Q+Z_7hSO!jq&^wtaFxBVk3vtedNG|po$(LELs~F0OGSSQEQHOWOGP@D^9{u6?Zx*IiX(eN&L4=4{5P|VVOQ6w{K3~5@xdKOd~k;mAKYog2ct(kcJPpMf~}n;wVXWxg*W1Q1T>~#kyCb&05H4fS@VK$rePrBn*)bDg&I8`EPaKS@K-b7ARro+IG%8x3QHb%s(TXeH03TXozX-9>%hS|fM~~ke#$)8W8ydTi(beG@hL9puL78kH-UN8kzwlI5do-_um#x?^E4?kLG@9MVev9#Qm2$NY?@~*@lf<{92H(-Ed=?Na*_HV)m{w!@rv0=pEfXT)@NOiq{u4DxfluRr&N>TP2|T&%V_$L)~KNr2=c*O7Upj;%A_)U5-)@8%lFZS@F|9(BQKGw^~Dv5jDbu5S`CtoSnbv<-IlOX9WVr468qi?6u}1Vp()uj!ZO31``SnFOpwTqn}WOCL0gVLlbQTj>3p_)#*aZqF}YX4H)QVYT1#!MS1^1X+J&pR>9~oT+DeM;FIfc!K<2Rf9O}->FCi^UfKD!pkP)_y#N;1%&A1S6L0c%zWox6cX;}I1>tB!~C5H8sZy@n6-llJt*MM83=zdQ&)iYXFj@33_U!>@iwLfpv=T^9tIr+u`TPgVeqWMkV^fMJbFj9Gspiy60?x^41utsVBKvr*ULj@oFf^M(Tj`|*j5yj|zk5oCVba{;)e_E+s=iWcMvweHns!B7H8O*ehBWQTdl(C^QhZBQlZK*0d&PoikyR@N?U(}y0pi7oEc4bjy69bJCOmNJTrMXUzcfsfR#1Wq98|Ee0#?XG$LOj`WyniTaW6e6ScthWoF~tOZySBD{`zCMfQ?VKn4J^K;F3f6Lzgbi=zo|v}tsPm}bTzfZao3Rp^-=fvqyvaoF^XXA-#?;T=#}NIM;L6)I`Z-`q>3|LHpWe_o(po)PyTlGIzO^v-IOw^vFy1lrie(%gn}5liH#)6!^Wan>)350XN3;pttcD&`c1-Mia3it3{fnAuLp1j!z>{MfEJ_<iKghopbQlUjsk}+&a*jP5Jhch`3u8x)v8}meHxEnTic}TZh%pOrZ|lpes6!YfL2T(wBB0s+v6OQj3m}D(AzO47(W*?Nmy^c82hla7k33oNq}@2x`Op4xYGDkE;oUW_)yhP?)~TZhoxT(f9U^xb8ZB_`NRLGABXRM-~4z)y^G_ISb{p%3hxQR^T>|{+8l1%_tp<rR(`m0?}saY`r*pgKU}$={IE2FW1JZ77>QH8FzE9;;qM~OYO`9XCW}Jc|K>&Ertqc8#BlqFS}Go;vv3y8L+B4EE6C2AebY+*<katfpUaejdSg^Yk;&{g>te>qd)#V)nK4}UZAA-^xyA>GU|%3s+94L_^QvnZsxPKk+A1}&gT^w*^zt-F{@@8&K`l6*iM(J}L1$lLj$H$7DDrRV{8_$+@=tTB65LR;k*6(Be)UnK9p=7<W9klaWMnv4(-JRn0$RDm`$D{1&=@>ysX=$U?5C8cdoijUE+=zqK6+;cGM)zG&f8$7>Ij%oRt|<SX2y6>7KBwPm`UxyzZ2GTfK1#6s<&0}FlKw_mO}(VBvg0C3A~r>%B3exjitS_=Q=%q-`R6;R^a)$;WiLz;2-#pbO^l8eBG{&h&60=e;jc{qH-jWi@Czb7_7O|Qb`&>k2q3{k~uuLI6e7_$0QwB+&T?-7X?g!wJGsV@3gt&xBVw(WVuRc_!H$L)&%xsb(^9LwdfWYq01+^rbdH+ea@&Tfh-gYhTFm+57V1rEH^TeOixY%cdiEHpgArsJE#@n6CAgP#_AWRF!mMy2yrWtrc2c9?AFogIa}bnatwMU>f3eRbSdXxwm3x!m$;y4Q2*dAUg4tSKJ}HfoJ1|*r3s>nv#tP93;PqrMj|fUBSs$A9U;Yy=t0;dTXy7rl)KU{deUp74l0PmV_{!*WmqxLKRDDg03A=y@Edzr3UkKEU`5Q?#?WlY5%jnZt^#k<#qtCini#KdszNe7e%a0H+572W9K;fPyrJ&5`+AZWa-|EH(2XO<P~a0GoZnqhBEzjY^2A%5cQYrTS1Sf>a8kt?Z_$r8LH@%$a}|t^pnu-4P*Bx5ij*ri032Dt?U#&E?Z~YZ(AX<?pt}QJDZHRK&x}_Y>0GiLOhfLkwo7d)KQ&=p&ZtnZmZj_S4ei+p{JaVkTU~N)Vp=5|fw&IZ88lJKmdLbx)y20Kl-vRS{CPtzN6^~RW-_*3%=0RuGqMv6mbeS!a6-GsVRMXu4{ApozfzSPGT^|h(!!VlR~Q@+5^(P*KZ>}s@t!CwfjL^PEo&UZ5L0`2v-aI8>wa`<w(Cn?z>irixD5VS?~x-t$7K%6gHaEiofdsqs_l6|Qn(^P4>gsukzBT|Fs;Xr_P%4x;(r_Kl*Bdo@eiO(_!SD49b%q8f(F1iYl`Zl@Sye=_9wFWeG};maWO!Lt!|+(wX*6bdX9JZ4Sir-soL8}$wFylIM)`RmPZ%}czM+{!ybod9iuF+VbSl-Y1<hSPIw)!paIM%4%#NB0;C8l<e{V>zMnYlUUZ~8+}+1+Wi*lxeEZfhZh^TlzLLOztaiSlvBK_NTTv-36(fyi5$L=`RWPz&AZ9Jjfn#IczG-}(Njgw#bfRbAFvoIwOGTI2qk^P}Zprv*^D@-FS%Fq`$Q;u`yXzOH(4Dr`7opv5Ww8I~Q0j2^3A>e!Lv}09lxaGPSH#2wR|VSiww}#XH2ROwx(OP^_IiFpu{j&K>~T>s<-t6Wz;w}ruyZ=@7e+$Y)9Cb!9D}A+ARk}5gPJ)^$00UV2v?V@vTF$e3&oN?-o$JNsQ*}61iZG1e#_8_7hW)#=21My6R)0k!2bs){0Y)i{)gv8H*+)asMX^72-}Odx2m7T+0&e%pAuvO`k}7dp(rBMz3s1_@9lv94-)WQzp1!J1_il4ZReom6pFlqOl;nSqYzK3i+*^8D+4=+p~p4SQW+t>t72Gh455r38JCypmzFqF1Zxg7WDWIVJc91SL;d8SE_T)j<AD-AzZn|nj(*>L{4i$-<6uq(0Ceai%3_3Lk)iXV`cA+acKl$9NKtFF8ibKIZtvCWVx|=AJT-u^U@0WeA$2gsX9dS>$Bz1*L(E~Gpa--dK(9Vulf(kew$=OVEe_32z8i?@B78CYpqV0i&f42bL|(VTWK^L&bT=?QHyoQsryQyMPtwV>D4a6T)7RT`RFe+=snCu(<_FrCtXUzQRDS5)c$N@&vj2$0wpU4AVFK5l(p+xN#wD2_uH?5Cf<-&McuV)-uVt)GSZ?bv1~%_MiNk#ZhpQYb&^75AW=i?2)3egPz#_4)1unA|y=s?Nw_eOzKq;tc=-5Ed;IaO`BTN_CLIpJL>M*a4!6T<;hf|YYlR=J!`IzQdK{$Yd3yWyz4BPH8b3?*2#i5_IBu&!1t&`5>8l~7l62FHS(B&0mqmWO0@x5hDdS_FaUZ9N;ceTJ_$nJh44${h=gWa~=I5+|JQ3k-u^G@%F8!O%cF*jl(OL%k-6ZLrqrPTw#vY2;&3LB7MjI|-4(LF~}JxAW@Nxj>9T!+{=(DKee_mQ6V)Y~TqkSiMM9(bo`DAnF^qVHsr_ixJUj=*b*h<~)Zug~lZ#+)TKM_)iWS(Xh6+JoVWD7N7e;UX&UnLv{a^oF_B?cwFY3%1Hxd`ST?oi^q20%~_i7CBz5`kf8cmx?URB~5SEKq>nlX1TkMs8LZ;jsfEKr*SMXIb<Fy8M<+Y)M#cUpQ-{L6$8@p6IU6O81b^81Ly}9xqATik{Q@z{U<dq$Os2Y;08FQOaVNEv>$_o94bSE`vgcKuXBSqydP#i_fGaIe08r{Uzwu_71hsL!dVj<<Wo>3Ia5NgY%sfmTUrt-G)%V8V!o?93&GS2Eg|gd2Gpy4dZqU5OE<1wAWa`9d*l#gM#?mS_f)V&vA(KE&^+ah2?z&q5ofBvEG9@z?k#ITzRUo5Z5bm~VGuYX2nrnpBC_H3wFIKR(X+$Hx_ghi%ZBC+%mvz%MiMyyEV0B#2kq%HA@%tM6K4vAsjcb)CC6Pi>@`POzOQ1oNOrdEt4{$&<DHaI^3NN}+74~UD=Yqgt?!eZahxSmQpM}2+(3L+8SXB592eeqi6h6j;02A7)#3|a`YD&7B6?Lpo*pq<>Zvwkd|#ry4G!VKK=k*1ckfWb<KNwVCysR^bHTmGlePt<1e*M>b#;DuR+3#&l&rKWOL`2z?QT7)b{gnf7WRtQ!RH0X^uk-!N5DGAak6=U$NGZ}3g0BD#x_Yq`pt^hzCWMPsqg??e)xFK%jLbix7YixC!DQEs?6f^GJA8b)V^6K1`C(?J|~f*@wG~3D6YhS&`Q5h46RnS9+M9yF9(i01BBGahH-T5Xab1=*e|cbQvKH>Slf*E!`x@UT{DWb;mguywC~U08g748@qyi`fA`XR<G|13iZzb{9ks}!1k$UFd@EhzQ<z|B8`U#{d6~6~bI7cXd%m*R*Wnf30`mUq`GGe0lknbr^}M}}<3G_0&F|6}^m;7uFd18N57<|G^1xfLI@*es1NJamgiK>)j#6UY*{oNu%M66QR*6?{%@JN`6|2>bKOBNVw5pb%3mT`(J+>v^_(Oa0t)HvxnoG=@+VBi$A^FSpH#^?M{|OPuE=j2)J$*yn#IU!uwOcYnTeAJ<3f58D#%v`O(o_ML*BZ4=tu5}kB0ka<L)q7cou8Q}Z6V>bUfD2-s1zqmL7+ubq_QI-C3+`7iWK(m>whPuqBUxBJ{4R~IDad+9_GzS9qC1BDLQ~+%TR~nlU4LSa&A%;F$_QlsV`$np|nGBqwtKyjeS$PG@8w(CJN^=DNF|uGz8FUF~ZPGmjKp*VZdb0wZ~6X_N52&QHm)JytZK?zy+?6L-+p?H=pEj9K7c3-uK(|zTeZmE?o@AZEG!a+ZUJ#N*f99c=~t(j?Ek$T1?BdPMjNAHJE31cycIfd3{r~kHCD4<0S{(Y@D$sn51EHESW9kU6=Mob$3W|U{x_riTW0xtINI{%a_yHd?|G%oj*O53$Bw{1fvp1JEE02b`qjX5K%U$%%Do=$?1(%0wHIS0vlS&q>H?pfPeOF-~D<-j0kLq&^ue2%w@&?J7uf2OOfD8pgOl|1S-)`D;52fS&RKLT6bXto>j~aODJT@XpMq6>TvEZsFmL*TK)Zwj(<Pu(4K4{ug4EeX{G!3yL08eJ#_J%0EF|sDN)%#L#>x^c92E;WDOW|z&{Ckac>zKNO)p-a~+V+g06_{%!^g%tke6~f8BaEzx~lNaEwXXzx5lnKX3l)zhW2!7!>XsPlzW+0~edbSsgHi&VxwWChZ6-z&BK2CNl70eMN%uL_T@S>J!rTh)M$lbUQS&_FB6{>TJTR*sS0(g<1iRU@%5Y0q>+PmkSV*N}L#z0tV_>Ho*uMOb(B<MB*jO{^-N0wzhN|8@o7<JKEY#@s%6ft*49Sl9<RK%p!m%{=PZ?x7kbo?eCjk?f?7cr~mf%m&>o7|LyAaA7=mbVe!NKhvnqoW-l9T=3e#=vu$cAlgVop4?ZAU31z8`otjyRnM9P84wiKBtSl57OHe&%R>jlDK7(cv`EoXI8CYYHWO{6jGaFdzilbLoz2;riJughTm>z9%xD#k<?Y@X2PYgKa4)UiKAiK8?GLsH*ZQrgf&cT^Q(8Zj5&u-SAEjuT^9R(`;W=>8%fjuQGr0j?aRd9+H8#0mCzD$A^wb!BATb!@0+_$32e0PPBDqkZh%!`~EIm2>B3+CVP$f%ITf@#T4@$oF$fLid+&Qx@a2>&Du;z<}pL2O^;F3u1!!W~3doI_Wxvpf{`S#NC<M$B-x`I8*Cv-!e#1nOy>8bgz-aSIIn(Dqw#K|)n$%sqUWduZ5yF@63YJniG?C)VJQ8l#ND*$mnAG$vv&lDNYc=sLVcWY<iO#7ZrEH1$cOa&D*&8m2b9;P+HukAZAT&->A=1kFaV3ZX(m{o1g~z{pW@7;3MrVsSU4smP;1JZ>A{GB9KBuUM$iOdYcyv`Rt4A2jmD??5Z*kGoW_fvtcm29k?gR2+}_|NKus)4WG~8n9)iG@72wFgVTl|7^XD*&Q0@McPYv?*27FjG^7&*EVvb*DWTrI&tR4d?z<GkuUl5aBRGRr7H&~R^p@FVvs!na`5J2z5aX^giW$B0Gwk|)4Nogx@hHQ+FMOJ2CXu=wJu5~N};oX5_Rp8i1VaoZaf0pd{t{?Ji;?b>X*sYo$p8luoy5=bA1mUd~pK+i>}8cCvGHKlGSR+p3CtaMe$F90!fvmEI98VZWbMPJ8lkEa$~!Ua#SC7OW~YK${B%!gU5Av6>2dw9&B?M|4C8~0s@jTw0i3tQIbGzYK(?59h2xVWJ7-&W2hwDsA^<TUtNmL*gzIFgHeTCRP!TRUdZLpbSZ>~2{WTvQNjxWr0{ccxvkhb8=q*dlSC~bEEJPV2)c0Z%&?Pt>^C9qPY3#1x8)3`5H_oXzEd(#JC%=Xd}(=rwI{qoA$w3vi8n4AIDK{|=Da2=#GG0`)tLgGDC5ikW>TZj@q1Jo2nHj`a)E#{!pt)yLwcr_Ahho|0{nz|;2^hXb&Z9i+oxS%dPF>J#8Hgi2V6&(|1L3K<l0G*T`b)W{L25E3x?0+u+l4~O8U_syp&8TF$>jOwVMx>PlF0)A29glr}2NZV@a}^9#dW#r4*n>+TN01?nt4sDv&S4l?I(b`s`e^pPg^^vrp81c7xi_-VOWNVTimM*jg?$DQ4tfLRIKMOVR4ob-G;&5~JMfix2BBmc1kCa{6cy_C;4!fE^5$!VS3P74ZYvp|UOn*6EP1&RK>*X@G*?ka^j)HCDYOP*V5W53;U`S{Rn#4s0iykmwFf6cQNl!5&yb=y`(g72D-^hy3o4-v{LP0r`DUejj8)#A&V;ah$aW_qP{s?3je<Ji55cp5uW~snp~VhKoFt$&?A?mERtL4k|`Z6$)of$uU^dR3V?cXeB~ZiDEIdX9*pHDD<3{F5w%C&Ze`_ZlIL!oJ&Q(aMe-emQy4QxSf^z$ck(|s?t4tbjDV`yd$d-;Cm#6y-PJ>D#;Dz|N0Nf9HwsSbe1v9Liy#*q^TO`EY>igNVQ;t$qr2AF}fMgbX?6&9fLa+o$Fg=r|<Npp_!RjpgY<gq_5{sCCyf~2m>`SQ9yff;-iesVJkysYl7HFbPh`>KP&vkAd24rO7V{ksIA8HQ1hTzguzytM94KyJIvDq=IH_R^q_fqu$4_9C4H9|X^)MUj8vyiw%DtL<ri8J3&eSKhVi{|B}Zsg%;otKCtWUuR4`a-2O;K6COt;J101{(Dj;XrqTfd*DiNDrwBWmEVJ}8R_8`KdIBJd^e$pM^`Ro{+WWLrs$T75dgmISu(kk*BTH9Uots_8{hBfDvmH2U4hh5`A?DK-r2F%t0lcZ<u57W{W(OG;L_Y}i9_|yi;nnei;P-O3WSm5@~5e#*~EJ&9<m3Z`KMG2^WtCFKp&T37_2|&}B$5r_0q!eObD>)<a&JYw}ynRgbv0rpGK<YFJA)!bc2F)wu5R0_f+OMrg>v%c%l?nQVpUj0xI0%`s)MPO;p1ly*F+RoObPRpEyQo}Q?aeg%qGJ!*Z4>uo`7BVNPb=%DIQN*aQoQ`boo|ecxMwKX_|Lk6b8+F9Q=o-dvhmn3>EKpIG%tdN@SM1{)jn0S=px*@Yd^>Qg<9j~OVNY?KQXj1eS<>SiI$C4dp|Gre(q*JFY<m^;r)RG71$Gn)_Ev>xLxc7r+dN-2$`0AL6#cCXE?<EE&|m?Ro6dN7`tdtCaoZzpu&0k429g-=zSwGC6eRD8iM-Zt2?VbNIywmdi|!QgsR`A>#ED^_IPCgbljmG%p`a)JOu6y{vGaYKR6QX?Afg3EtX709I<O2H@y8ISzCpcDcJ2lHSg9zQ0)f+!>O9?%yIRVMv0cikev|n!?FgKStL7dRT_>VTail@F=+&jg)nVL!t201iZBL{z})gg1*vS_u*D8VRRbIwH{u{3aH~jDrX|)yC{TQiBz*p2PO~w|nDnMq0JI(eT%+l-Z}pw<vZn!kWH|4m#Zy`pwN(BG{Y_!T5f;MZBhd8ZMc>uwh4dspg*4ZZv|X53p!?}WHIB8#%IXLK&32vw#5jn%-_9n@L80pWDIm}#{S!c{)Tw+P(4wBj<`S{;ab1iNe5coLvK#KR;vZo`E^((JV0P1kNvc3q4c@291&Y%JJ>R-fzXH_oFKd`@O%jFvO8MrPI^-wCgH>VkR5B`f%22{W5ZXqIC}%HGgxsT7(-D32)7?lvR^k860+89_|BuQ*W`eIL1}WqfW2lcQy`LiyHAiKpYou4L+>l}`ltGq_!U%>$uu%O<)S?1CA1)f6^*p&z7YTap)5UNyVk2Jy@ZAp8I_Qp0J~&V<qG0PFov6zuvBCRft#<FvWDW}r`t8E+h-q@|+e*S~R~HHtnR376Y+(^iqX5HhSm)c*852|t$Sw(dEXqZAbit7wY>CCn?u_xCpsw(lQqkcxxkx1Y5@KB}B_Ss>4Jir9xG5q`#&G?so7=Z<qQ(Aq54SevMldjj|KZqP{L2gD7!Fu_OKk*fiozQl!TMUrUG4XhH?0<Luh%|<TB+?@_mR<Rou<sdtxe8QG{1`xbXs9{Dl}!Q7^vt=ZgzkTAAUjrmSBC6#7~%Ol3j`0%}b^S@E)0byG)10z8H{FEXuSF1KH_mDiebRfZwtVm_jCf5q=ZhQE?SJ6$LV_TfnKo2tmQ2HwIiOmW0C|8Jf4tbE-B?kTsnljxhr`m3NIctNNeK_@%L_$y^qAqzuQmbQC%mGhb&U;Z)ohvOoeVHVCg78DCL_9<X6o=k^xWj64nus55xDoU93BGv4&%jGPZA_F<rzc(X+v4<Kr`aU!2(cU1|8xyTR*2dB)|ckPJbkl{g+ckPkq$J+M+@%Z8DXXs1UuHr#zzQc2pzYxz6fx57yjkr{NZ9=_L2_t3L3vAt0QgQ3PGPW<KgHQ(qWwC7H_|$^F#K;M1xdMsEI8-N&GI+-><-5}<Xc=G%{~)K14LAiNlbW2C6Hc|m7cZmodNleq4AwuLz&s~-8*2EzP(l3c0!pS&&+MBXossP(T6trE{U62kCW2-<<JDsr=7EjyhT>j2g@x}iNmiPyvW-)sCiyxzr4=Aoqib|qQd6z$gjGZ!VwoU8P?``T>jqi2&}PCK?@u8(9Z0Ik%$&*3=Rl5*MrFVD4z`kl|1>vYr>3&GF%I*M@HjOJD}pvav=qBo0xd*F7{+x`#$?`94%Xp?^Q9-e$n4_@FOZ-+;WZAjpx%XJ7$m~sj+{p-%dO%GBQmk?_deLCoo^{LPyM4gc9tafB@-2(_TWC9tMxf}2y7C|rn}1!k41N#rZ-S{hg7}JFm_Jyj-?wVN2iu{j&)&*HHj*Lg~G;k{I-#iU5iDPB)ofI4wMXuC0?n|uq|P-!$q0B$c#%|87>}(R-(DCaM%*`Qh)-5sp6=8S&w0W?87P!t`v!tEtDO9NU|m&a*jEK(L#+p(kQ@y@+T(ywR`IUL-y#I4o6RbP`4A4cq~&+XLC9{haNsn6c|XJu=|c?kG!W|g~0m)RYmavzXsB7#(1r;0DUoUXKb!O1}4I6B=k0%q)T^Ruddb$QvaG;`oI2o^My87a4!?04cx?<Xx)y%f|niIv`qp-Nc&`NPuZi%y^`2sl)UAp=@&6HTO?J-1MQ0W1zV`iC#*JV4^}DeB|1y!MvQPQL+}YPW4xSCmF=$y7qeBJv!nd5gPiK2f$iPrkLq{75z}VOf&5}A$_Nj;HimfO(V`ZNRr<CGUeMyEB;H9)EpdP(%V68$Dryb?2?nf*)25R{Jo=)$yJ1WA<Y(~hTK$vzu+5#O$gm}tC6h@dlkry)$M~y~#^9H&3#2xX->$80)>mdd-_jY9VsBWX9jpR7OMwlD=&Yb#Dq(Gk7YMgQx(v}1vT%?PwS{XlJ^^f0Hh)@#D%url-<Zatnn_IVvW0xf%T7!die(#*qIxSeHpY=PRta**P@KfQ>#G!(Y+;q+Cy<leaz(woTS1qdPc~|wZrV2_AKj_leJY_%6n;)$lwkFW2SH$fUIQWLC<TKf(-~aA?#T%Kt|EsWi!h{=05E}t_%y4^Mt?)m{7qs8gGu!}k~WRdub(T~(^eJ)XEp4jWN6Tk4$>r>?QGbv&#r9=xt=5RuA#<2n!C%6Ajjk@lLrARLlOF1K#C3x36jkOskrfvOkjfK6=}#tz{FO0vg!%1>9QjV625&Ay;&21mUyBdm`w!ZMPOVBr!dVn1>@zIZeCZ^dg}=F&Qub_YuJrh>JO{UU5b&;`X_<Ek<;V*y!@wCmq`%O)vjCJ#5GRa_nIH6c3@w7Tx?k-{!E0BAuCB2=3Z^%CWSP5@UgluWcuO=UU;5F*rJO*!cP<n#l}q%nLY-Lw070>yAy9CT8oQwrWpE5SbE@#tokP08!0{HiWy@WeQl}t(0IV%3%fL*!z2H#Py_5k%zB}@U;H8%BbLUnQmL;j!#hM-0s2?JwT5db(Qj^6am{|~aTt}At;a9D`sbJju>#;Os&kD@f8_r0kweKlVJlvY3>H46`p(v9U7QoF)rRNNIX<^j6PPeHL;D!I8CS|yH<O=rzA+*d?VA@nfNCV=a;~-LyE`aWSHk$&mt{L>6V%6`>L_KWTXr-<f`)A~>)L&!b5WKb!9fQSGw4>MBH`LF$_kYx>^XiY0kCc|Y8A%N!A_Tm+Mj@@^ln|Gqm)w-PTIufH!xIw?dkG}ZBIJe=A}_kOlBPns(AHWzFYE@9ZZ^CaGBxxSVeJ+SU7T7Q_&W+<C+^Ovw4inM8K!D+<{ROBDxBAH&LWW9fVMY*j&+}*Q?95Cl$*J&k2|mY@T5#;A!1t+vsuvWJwjQ7^7J<@r;aYgSMaOTS%IZEFac9;>QXkoKm)H!O=y}ftOXnqO$KsAhsysXC2gpY;|-XB_S;UE6QW@@ke9`Mak$yh;P!bM95({mOv*~@KFg>N&*+iNJ>e`MsSUGQGFU~V8~=Y7;4oybMcnQX7^Y@Tpb6y@U?p5AfxOK)u4S@c{hRsNW5!AHX=f!hT@_&I;Lhx!rCTYkjN$Y2e_$@cynEV!<*V-T9h8w536s`78I?-9<SPrt+cUEg~hacHVjp#Vf3(&5C7~%BZ#kG#NAdzIQ}g;COC`P85Ac~Tg-j$#f6OjBWt)D*PB#A8SE+VH?$%kBZ7EPz7Xrg$Z)he91+Uzm!C$GZsT+V?Q_&;F{I)+(Txf@dmoRY_EB6;(@P^X@6%RXE=p`1awF88dy7R;-Gxm+E{FPX4PrIdlbiy<v*<@kKc=DGb}fpth>bza@d4_zIP6bwM?H@)Ga^o8`d2P(-<?;8iABVqikc!cJR~Ik-6{x=UhPI0UFc*5yc%6z?1LEHG=_9d;TbBvSyQ2%tKi2WUc{4gifU;on(BoC({82#(RQ|B7enDBDOR%$eZ^!*2m^M7A32P`&WW3uHI6We+T(qo<u;+D`x%bNql%2ymHN@OL^km#qj)Ym|EmPicEZ(KfivBtua!`kaeWW8>}`MY0$D)5Zf(R_a+t#iRL=2Y{sX<>Nw}u_d2<C&yS%;wJv2u#aHw{JnoViHTPaXUb4shNs09Ze3Z2<~ioD;Upy}I7vvg@83lwCSxJFQODY`+FLDo@IVG<X+`XiFKNf92=Xt|?-k{;I9QmK>GB_SAz+{Flnaw>d`apQmd`nj0KQLG*58H^I5btEsjca)I52x^z+RPf>7GE~h*0**)mz)oVkqb0NM5+}ZiRA-G<ByV?LUegUVtb22HV5D_3eFBpjp>va=?Mm<Fj3(;12{Ew(Dc@T6Lnu5R28Pe?GcJf|R9ISDaY@&Vv<ubiK~sB~&o1f4k0dwv`B5ZCM)%{$4t|>A{D@(_9{G{s?VbcVLuyz`XG+}_gsD%nt6~zkIJ%n+;4wbc5%x9qCu}Sbx~MdF15I1Pk1s*y=wEf7k9WV@!->b8^QXT9$1B!h%Gv>AO@_hW{zOvjAnoA0M^T>Qbzrgy5yUf8e{hN8oz9v}9?hs-qtOWy`hklqQNWadamzMmIg8|*R0ekbo_~yzz8#O8Ba3C0E}W>U=Sz&u+T#ik(STP`py~FwDC{*YBkEb*fR)Bg^z|iuDJ~8XKo0_qfH=$9`j%(~mW&wg6Fpb4KP@6bs*~z<<jMp0Hc?#39!!#pUFfnZetZPquP?&cJycyXjFP?{9wJ|$FWRR^XFQc6Mn%YWmY6qI$4ZRsjyw{fOd>+&kQms8Y2cZL+wlTY4!e{{<Y?4@@#?Xer<n?j`eywS#&4x)!=&<vY8)?$-$Ex$zCT9=u8BXxH}Y)>^{pMi2}giYLR~u(?04;1{cdmquLIBwQh4zyc99}evP>-gmcgWp>f_k_sWx^mP8!HY6GqH($^3D|01@V0CqVol!ndwZ)CiR6Xd)It<<KegLbE^`IHL=%$s$E+0o>6mM2~ub3-NHzyD+%K&mIvc=*+S-gwe2wC5)^<5j-338V+suJBIl@Ne9cf3+s)P0a4h5;x0yPtz`o+J%gQ$lG7A`pS~}*E1BRzO~!BRZq?P(4z{;SWl!@`vHk4Ol!%Tf^s{~QYJwmuH{99RWM<VBU{{1?ZWzi)TOV~D*igR_eJ`jRYQO~sZV5fhzhyU9d7)`XzQijoOOIvW)<x>A?7``}KkI6$$O?@lvcwLTjFAmGplh1}pl%vXBIBeAaZNs~DVP(e8i~A%1)A{1eYq}2BKv7&7st+IcWA0GZM-mh!ksXC!xt?2pg1Y(n6|RL4PEX%WG$Z4a)5T?-gAt;=@PT=^i&^My};~hCgB?mk3SPwSn|e@#LWpu;xfP=lD!gu*20Vb+H%*AlDC?~e)^H}RUijF-Tdfa#rBm9vK{JHhEhWzl&SZWuUgbZTsPht5A*9fNjBMPb$KM}9O-?pcd)l#XDA*N4S_2|sj5!$M*Bniq@3l(W7DT+#9nCHG&AE(t9E91+A(jh=a0ue%uhRG8*ar_YaN-1kv*#Yia8y8t^8tR5rSQGElIf<y|*C?@L_ugM~2-2N?Rk8I~P4%f^6n4hr|=vaYSlwnvaPZdyOHfBaGNoLd{v_qX)&7!{}ut*SoH+&zfZzFUWpHG3yc#F|x~DS%)VqOkxABn1@H-T<$FL2W^uZ(kw^dH-{m*W7h}9G1N#zn3Vq%zAguo-uCs)`nL;c<cZnDe0LipLX6h2w=32BwN*)J2qzYVrk~RFMbZvi(Iai=mcX(!bci9xH#aCj<VD21@=W4&Ad>jq=2mr$5#>IeXWSc}29RR&drsIX(IFB}?%sq-vMhYvOhQ|Is<u+6E~co3PGoRL$+TE@0gjwDY!20tmOG6-z^-cYu~qZ4GSZSgFJ6zR)2<t!OX~d*CW*o`n{;$>XN6_0jF1<Ya6|W&&?F;EQqeu(eY|y*Z1lhQ*x2GzQQVkRe!`B-VFGiw*R6Pxa~FM=_y?kO$RGnw<HVhlU%hk}c`a@Q;w(noX9wOP4Gi91hqw%VK^=8HJ!)Q3lq|=Cc6VY`n5~pBC!}2%R<WI|rq$JgD!^f&?C4`Vhf*zTW{sA@j;YFc)Ww}=0Fjrh(j2y}QE6)zxF1@4>GJg=4Ovam7^o#4&FeK(cG$xvjNuvCQtmFyGpEeDo{8Wc<ZNmm_DB*GBcFB+=+X96#uur<d+m?Z;Jr#k-boPEypUu>?_}U=P*x=o@08VSP)txV6vIOsDl-!%%K`kQq<Xc8dZC)tl)(-2&|agi<L=La$i`#Cd<ih3@ID9s43O=W<@)W7c&9f_Ue>(vam&@*(1Pu+Ds-j5K{wdv#*6lN-KcJVG>iAJB%ZQyvGio4M<o+BK;M*@g0fNwU3Ku;<gftOh=a-CF~gMQ#X)EoUN}A<yHdq8Rle-xw1S_VeNSlMO8X+E&=)CC0#zWW*x?{z(H7Brv}=I2)pwny$aGI_MYw&-m|FGcSXApl{KRI}jm*g#+f6sHWp2_*(~g=NI`4A8dyIvPWrV2`(3{+?mL^v+tciC7-6<?<mWzyDql}<@fMkWmMuH}y<Z#*0#B{fsU;BIx!|`e0(uDqGrBe1(4r$V`9I()_)gc_5M!E0^MFnlskvU9@W~c_8eT{j0MqEThTpgRMDCUl_9U(N+UVMfkB9g9`c~%L8$eR_-!D1HHRY^i6ej)Kd`~jI{B8dMJVYHrb*7c{5$qpsO(O6kb`XW>BH@VJHOlhsHZ6e36EzUJVPk9ny;@g+jej33nHIcrMotT<Poyua!4PbCnWb&QOpZ0T^aiDB)Qc(g+=f|>RX?i_rWuLgcNe-u1Hc%C%h}6C6R`n7G;5I&~QiP>U28OsK|D^P<u#=c?=D~eRZj3i=fm~cVd7`KgIDIVn6<9e=*;hys!W$E7vYzH-x_EYP*xpUrkAVD#pg#4tz4)|#ZB6pwayncRj$Wv&mMZ@ao5Cpva&gS0;74jbID|L;y7s+Ca1CEMe}UM_Vcj`+{_Pz~zxntj3E-6eT5d5=wfyWM%H((FWDuc%+h)U5s7&+33Zey)G(I=piB!soqeYJqKFY<53=q^*!b6n{MpR`DlkM@z$DAg*LdFC<dvQ)Si-p?m6;f(0EL)pU|FTLK@l{UhwS-rXvZy4`&tcdwY}mE(3#hb2UF|?C$qzjG;gO*1g^`a<b!T?FBqUB9_g29!Ru~<fn#@uR1$z@{aFG>YWV(*X9VF7|4N-3!Z;JZZ9V(wybO^%Vp~5yW4C9ZepjGM<OjT$-lRTI-_u^Ql$W!P2u`!F4_XnSJdOlKu@DAoly@xxPpn`GZicHW9+b8{40ipuX%U3@RLBP)JDaRAe3M8Dxle{RYGpKBUZ`sjoCSOLiLn%{kj4zutY2i}I>`EArLLkmlT4L`Q^hQYa5v8X@^;~sH;T;MFZE1XzO%J8-5<_j*T7(e}^@0f;mA%ib@t5I@EtvCI4kG3|=3(K@73RfNrGL2k86)O|7c606Z7ijn!5(gZ@r@#DPZw~;PR41#(s1b4tf{C;%#!7a;wFTS&^t8My>_3m_N6s;BlTLP`f+sMLIYMO?e)8ahLxcPA$H5h_3m8#&OF6A+Wv^|(rB42hqDmwoyv==6!KOG1RN?}EK)7ZOt*{1_S1$8CqScaFq9>Tpg3V?8!IBmLbt|(*zuiiARZ{A@Ah<TnBPrhrZS3VSoP@T`7>GI7^#RACXxH0r^(5}q~8{ZXej7Nu#B3a#>MeQ7`zGU4!OD$^P%mVLQqP(N-6Q+cNA;x4pd{g-HSZdxC6_(+o;xVt;Xa-4OQ*$Zb^t!&z1wp6T^Nf@aTe4M2KqVJq_4yCam&c5D|gIEh;(-<a54QH{7lqaeYP2F=C0uV>O0C6)w9Z`J36jjZp%sjB9u2`MUfixea{$QbR&MlRbUrRG}DgAZ)7AXhq!W$*D<%+NP|BO?TW@6M@zgp&7@p_GNlT_ETz~?SNqxM~=Z2hzKGV7ps4DGuG*~p+W3z{ML@K`RA74TL%W~|L!4tJAk45H|F5m!I@}UZFIy2%t}_EA&Y+FwTH9+dOQ}4%82<%0+`J>YsN8@2N|;^ytm#81Ttz~Q-Xa&)iXckjk5<PaHPRTvFWCrwZbqliO4^<#%H`8it@NrX$eW`;ysINk>Sb48!)1zY;@@hAX6$R!Q8qFbw=UdsnNfY$`$*w<AtPQQqbQ9-6{1Ije5ZJn2)Y@EJ3{$vH5q_B`}wBAT4@}0+o|}&}5IsNn00B<{F6?!qTqLd(tvmZ*8rkHcGSJ+v-QLlZe<>wbs+hrX@lT6$)4up_3}6&+`qG*JW$rqO_aJbHi=bvQ2c=kbD+U73tgv=_nQf+^-`dM>&PkI!75z+QWAPjYisI?d(R`Xg%PurQS59A`-^SL<1U3)j}w@I)Rg-M-su)n^whV#9`Q4L~`hlP+z`Y500ivcc)D0BD*bRnzk$rvoR4nInxDc%s{BGRauRJbGItU{~vPyw?M9r3OF9~d;^AYGOf{#1-14KfXoEtP$p%f#3t?ZH1{=Q0Z5Z@hLPxtTR?0a8S0NWKGcBgZ${@cU@lIUfxHqJshN8TT+Jv$BwSW5!GI${4(Xa!B0(xQ@xZOkSX6Zip%`zpJ@_F&R-0;9WzrJjxvlaIVbm;y*~4j5Q5(~V86D4YCZ@(0@Kz6@ipb`7Y)kJ9XBf+lmXjEi4mi9LN3Sngg@f2A5N{zI-BoP=0LqaiV!lgS6>yjSm6e}GX+Z=X8%-B8irR)@th3?39M5BwSeBVFR~3W<6n;?Jh;!O!=0JE@a#?Dtg;mTNrJ7)SD^}RVgrOVH=5-Jitzic`k{{2(GMD^_dkH<o%=kEl1Vp-{xWZj9b#!KI8>%2%7-0K$)nGH$P+wsPceqdKXl%Wfa;~=2Q(Bkv>|yQG`6y)-Cw-<oTsk^1yZmScyLYanQ_Hv-qPeA3)C{1m3HONERX$#?o~v9!tg1#=2#!OjJbC_f$vE`jr2>UKsMfx%ijy$iK3x60{z3#&WQbY+Zzb|{=FcoIXE)Jq+D3iH&7w*Q2kVZKP4mbn|2jF}1G>jnNUR0Qzb;EiZbx_KZLK;*ii^t8X~2zcy{F}(uhW|hT@2dUHH0_D8i9-QPG+K`FWb2ZveXhm63IZIg$8v;RH{iiGKPS_*h(lKNj?<Gj*`ixFQm&^=Y^K-_1VI)OyW4q<w58Ks+eyUj?vWwSE}EkR2=HX4i;aI)`0dQJJv}Ochuo0>NAPr2x=90ql`%}b~j@#h?UBPk}EXRL}QfCCbxmk1XMo(MYoZ*?R9WQfO<A%tV}DmlWE!>6|~ho4d`R|M-`SpJg#cho8tLIC&MUf@i5+9sNbsAKe=D~BOMh!BNz$V>M5vce{iY3a>G@)LqGMq-#~LWDC(X$X<>KFd>Y6~T5PNvTSzLH3~XT_34@kc`K;14zf;2PZP+&kHwiSRQI=UFmW`9+`J(FcwMIFDK~o&PGzDy(Iyr9N;TVbdnabl?46E8AmLNR+Km(1HZTeIMnKCkIKzQ?hMc=K~B5urri?M@k-C3aSu}&`*MA!r!v7Kz~!g0TK8P}c;O_HO_;ml%;FeY8~oZB2u7s^?ak2IFEbbdL`ps8Uv028>?7VeCMNVSM=SC-yzOfLP#hIt|*09yM3Pb3B6*sx53?g7Uv7$?5ohI4BX!dC|zAer+;@<|46_0Hyg_EWcb5h0yl;EfO6U32JoMNyjtOarJ(=P&xWL~0tzY^gK_5<hKJF>}sLkH8<E&|<o)zFQltKsD{s3jJGKs=|D@h21Xbev|dmXB4%jDA3UtpP}J3AP-HiR_*$ce$0AM;pNb;1hXI>i9o4j+6#{&uHM4;7S6=O=n6kp7flA|Huk!xE8+x(k&s3}iaicr0!LsWje%lOFAeI60l*`lu2TMn%L@82U=z`tpdPalZlReGhvcK#$EK3jm?D$Rb(sQ*Zhr=>_#7S2MGCK~LP?=L5laDz-G*;Zo^Cx|t1Te;rq+yy<hAAPTT8)EJ$uv@5;@t~u?5ih2sjIPO|h2le$(niy`uc(_DDnm5sdL2nfPExg{yeCOj3%|aS7Ngbo|wvYXIMtGMPNT4M8MABHQSP(T59>7R(CHrcxRaMVOcG$a>&sbgEd)AbS^agG-Ptwim&A5k6^3HfZSmY+o01w?ER$nMHd<Y)$T48a6%oQ{2Jq><kuFE85L$kDbxPwOC+VOV@e><zR-wdz@AGQ=J<8+5GNefok<gvQ);5UFWmqGk%ngq>;}fEkV;jdc`cT5F!-;&%jI$JMoxQbgW_xnGXmf8ungwS{9SpMpy4{c@d*h@ZSyslOck-r-m-`R@>+_-$X##^}=DQzAjJBo&r<etcJtDI)p$JqWO`1n+9lEq1osz!x&F7Ez#qS+cd(uN+e)*RUr}xf{j1fI2*4Y7w?MwCnW|F)y#o53=n~lo+WM2@(y@8iKx>>3>G_!P#3%j$4?vOj@^x>o>K7<-`Fw2ddK!K1_|F%QjPYJ$V>GfRlV`eI)12p+lc$ZY;?dmjGc5Tdve0iD&zPcpjyb#!-?t&I{%B-C6aczjFZK>NiiikxT*|Nu&~`$h|C40QkU)#|71r=FfzB%o~iZ&K1jk|IWZPMf^j7E9UCFy;fx?C_RH<|E}Ke4Wz^)PhMY?iy%)4+VW!mNo+Or#767_@O6|z26_4vHl2W8Iit-K%4MnY3U>(oE%+sgIdQFS?EGtHM!L!7{Ek_&Ige+^E`uesmDtqp<5bqg_2ej^VyuDtlT<f$3u8C+JT3ctP?a9wXB+ng>sT*WH*_lZDMk@xD1W#SBFK&8F)iIG(bmN@2+p;FrA^k0Dtaa|4mzTQ#Ukhx@jtCXFTW?zJ3ce-H+_TyGy+>%ODOn+#h<jSY+gRx$at?Y0iXt~$L`3-ImF=ZP<zzU_g3?GtadEWmw6-Opl!!o`4wOce<4AU5B||1xdcUHEN?XS}Cl)lk?z$$gbyQVaa9&=!lG=cVV?*EJPV3Z1O_sobTUGgx8x&=36O$s-0SSn95iYGwHGR92I4rgQ4(hp`p@k<w5W}&~6vPO@imt$}OT9<Xv9_U0tp+R$Ge?)?Eip*DK`{-3HmzvXc_cJ7(LL;<9cUzsIvY0`#HY;_jshDY){ofI5Fa+&d7y3Nbrt2iGxD-)1n!dlF}$=Zc-RFj>=q7U9CMMAY3LmUYNbtYT$@JoIMRMGYDScQgRT8o0EG^C+oFa;PCeUSu3`j%PKpjgep;;Lp*Rn>E8DkkDqkU2rQ+NyD;>|QP^_rIu@@qB6j0^RMXF9hV(x-TUgg-2qV1_IEK9bk+VWpWdPbGcQY;$HsVFasj3sPLl?Vcp*awVd)2H)=QYK^wAUsLfEWn-W4mbT){1ms|j_QX5oR`TdXuDLJk~G5!FP+bWs5+W~a`|+Q(tlZgEU;B8I;CphzT2z6T&iEih<%@W^;<XUS7t?(4m6NLflAP_6-m(yfIvZGStEzH?NLUe>~k73&W+x%a<n8jmJ!QSGNw#`DY>GZjTKJO#6-Gy5rAdbI!H0Ip20V2xuV|vK2t1McecUTyuunt8nqlY71^;QL)*^fEIb-4Yi~Ky48-vEGf5F_)hLlOCX}6?;ir}lp)9MP%bd&P@JgVZIbA3MWJ%&z+jIvvWms>7zN(y#QDvfE)JROVf=rBVFvcxvKE%S~+AVpST9_H}rd7Qe7<Irjjv{f`!EGeLv%j-^rGhfFILGqGSxW?fTV+^c*Jh6+qM+rA#jwBF@C=YEE-+;TMbRfWNOY(CCqwz}+<-R{W(F#}*E=wDvb&FMM}xukLpmapM;dn6Z*MT~hCcp*#fw{#{CF{=L_pIJ3WCyv1!BL0a_;`>2za;}mLroTTTY}e_-zTQy^lJJhk({X6C=?qf+b`m6p0^2_YB%k-cBN&ze{ND`vnqH>@bkpnWJ^^YmL5RA_&maum})w97MW@v2-f1nuh*opoxTll{byu;}g#}F+#j)>2)UVn(eA?1J;`XNYr{h-dUP5Eo($16S1RW9<-A)b=ZCehCOI(d|1D&@?3u4+XjJgtG1PagjLs`Q5;GJWoB}01!0tZj_2fkjgE;D9p$9V&s>iNr<?E<e95$LrF>BAcgWp2(&U$d-M>btkFY%^wy?_v^jvh9ig<XQ)^f5YuFJf$!42<n^^2grJRi&;C2nv!@w1~y_y0WmZbXVG?v}#0%V{urhDN{;sX<U2drX45*Ivv~3?K@>#tG>Xp7u4MaQ$NH%eS*){c17k;p687v9KcGI>)NEu-bs7783Yj9*Ll_GY!!}mDn-R6YBUQh@zEo(V~g~$&<+NyrxCqWHvL(aTjm{T<flAD*{^$g5|@Jh_tc5&PIT`?ijR`&5xEXVrU&N#dVS)o<)Rx4u6>{0Rg1EDln)pqEOSOb4Q`gx&ULLPX<{6H=&!dI{WnS!sOH8r5h1Y>oB0?Xr+lF;OA}<uIdW)UG!G<9iXJ*GGGC1N@xbvvX;ycShwNbQQ9)_nNDKVX&x@>NE6LKcUldcODZB~pD&=%W|&y)wP><B2%0FD6M8B2hH1j=nqY^ltwDk}f!E14ngdWf7T?CyJ1Y8%L<f+NA%@mscHOy7E2@iS?;$tY&{M}DjGV@a8=}p<-&8SJ*o9Gyy?+@F31FLg^AN)FSi%cRUe*)WmSZO;00T2W+8f|?EdCoA8`uK!a5G7CgbsM{ar4?rI(6#G!{#+@dDW?Hz0e*b;b8?MR5{cns8|XEt3^N*@>aHw&HA!2z%U+#@2=EWE`jh#m#3|)H^;!&@yIHkN|i?px>V8%{ATrpcjpP|sy1G9YujsPEojtCp!H#KEPyk*eRYL$C9}nrm};>KPY&fsV33h(=V*1?gIZnFd8B?CCya4%)huaGVSefXpMQ9;Pc0!Wo-R*l0Uzv-xEA9M)P{wWsa#EU6jFuaDu<ek40tQ3oFW=9MzRE(U}hQjwok(UOHw+vHv<fa0VNj}#O#g3q8Z_zIQE40=ri0-v}d1?{zQbKgV+I}DS)yG7;bkWEuG1Zjb-vF<2^Xc_L*arw;zQP4|w!p)=+Vuom(|4B1RHM3`&odr_jQNve%kUoOKWP7?f&)y+cVqGU|DvX-sni>}G&_^aN<=7#hvmZH!xIC%$%eTU4TeljiXB-r3~Ln@hDnZzxb%RL)b9x3YoZ)*b>E$w&X^4Phk6KVLkRtVv;tXc-u4;VI#|)k}SG9!R6pJgi_~pOG^pCz$Z|xW_wR$ftfRjQnhuFd{=lra0VP-2104uYH&DtJI+kc0i&=&%$8CO&XCl<eeGSfU2bnPUW+|o5~oo-zW?FX@AV|L`|sGVW-x3XaP-^GYzfr-BYb%k0rc)?c`?fK4#MeM9lIc&X)LMOXL{g+mIqI7-oi1I}lp^##eXlr5(>UY(nCaq1d$Fx{pmU-09#1PRI8uvVpf^<U4C@U?i-QGlPhUDuy7X4Ncu4C>MSeY?KnOKK`E4vxm-TAU1l4Byjl4P-NGLGZ}FnT?Gx9<*-MD6+dwYA{0T(6k)>A$waIHhGoFurN}PCK=%bFu8nnCaRnNfz{TV~(=Mvb-NL1rsPc65^+JR-gi)si_TG^VnF^=NunBanLSB%}7jeWPUJmCPW`s^350o!Mm_BNzGN!|a1(mJlR4MqiG_FMX8&<%Ny1%iyV)eDsys%IV4{d!irFYy(qbw{77TBk?%pqf;cxYluVs&R0A+|cR3)gBqJtrj(`R`hjEGrW)rp3`RJ*kZ=Ut?%1+w!W3q>qQp5%$rr3Mg-I85$}!&BUT7CBk}}k$-7Ep|lZJiYg~ouM^-^8-mGjS_8vr9U<eeW)ldV_nju-#`_gT2r(rzk=Ny$8?oPrNtG`)ZHhh3z@TZGkJg(_vzZ9(La-8xUazLTUJ(l3D6rm1+>J1$&@zw_ulQR)Fx3h<C}AsFDv_rl(hSkrBuB$UK&NEqhE{XjvvYbPJK_O%hQve_eIqO$BG!u%!=1)809Yt~N62Ol8&hne7>#k0mk6fI9mxy1(uMuRD$rNOje|r0WhF*AfvD9V0VPGU{N$+tOeQ=)kR%E?a_3frx8QX#-Y$i-<?yf}0@6)cg+hnie%TDb?Z&K`Md+y1j7Tq}erR2go-gq}j_FF&u22>R+7jE4#oNC66fKsR^1XU)4pQxpA17Q~l(6n7n#95grKxoAaJ}+~5U{<2l6&_HOYey`GL}YlR>ESd5NuDE>wmf;vVVx8Qe-OxfuClDIAkq7UxtSYy5X>Yj}H5iWfUDX;B0?(U&VC9YG@uLh~Z%XTASGR{OL;V>v`L@=fk|V?jaj2HLrv~iWpm+FQTK4m|T^!qbYtX7@j;2%2Opu>d_^0<St{FUksO5?4Zioi3}8;n55s936uoy)!tYb*c~Hyv&9o1auTCgFq%NXnh9g>cm?2lCof*eQH=d!*?YfGJbS88I2$gJER`=(+<q>2w15{CC(`9|rkFpP&E*nacP@K6Kat6oc}4Z8;jozRC@I1r#s^9LC0{u2Q&6OF{OQMj{=v^Dem<7^`LUnB`}09rYn230t<=iG*5lcjp?}P>>LaSM`0*Oay7Eq^%a{qLP)g!Ame}6!ANY0ZNbdk*LT$O1nx;NyQqy|)GlUssMCVUIGit$n^(<M;pv2?Dw=^lx<HkfOJvNr2w5xIvX5|>8$|!(Cy;0!h0dh)bG8mBB$ulWIM#xl(zO#vxE%V|@3nybT_N2qH+U0c&;1=*uu}g^G5FaVY7auGyz<=Hdb!Rf^F}~>3;{#DWNr9cLyF=5FREXAhH=P3(q8&d&ViZ+8LmtxH<cQlQ<^aLBFrfATM}x1D;|02@M4<Lh6>?*2YZy@u03FI%V2>)ITo$Fd@zaM3xk9lkcI2&|?xVj9h6TgwX>~%N4SiaCAbr{2L(l14S8Ozc_FvE%oPIzV)+1;AP>A_`CN-JP(`9h1yTgt6Ia-kECgI!EL{PzgK08KdU;;q@jkW|`pSH_iy3WO1FG)L~T--{zT*$?}y<SH=1U}psU_6*siB#<H1R+3P<TAKyBT3ag{k5cX1yA%y=s?PWc<ZDq<2~zQ+OCq!=1Z`Icq?p~UMllGO<c??%hE5##LWY~Yx^VH7TFm7S-4va5smc7l_O)ag<=LeLk?LXS~M_Xc*H7HVzxaZ_njQblqO;MGlMWnbWF7jUz!FSG-<*OrXpp>;!C7S)>z}AQp79@R!%rL+0ie=Lp53Tttp>f)3S97*Aww8s-APnAFj!4d>d!JV(HYb9b`Ad4Y(R?y4P3Ip+k%UENP=TI8pSY8fwD6MhuR5G>$d)q{5TksX=vL8qplN{s>F8tG4VLRCS+kuRd^zccURCbD<0e0M@KAu+a5{#7-ifG|&V9%+v&dHY`#xqnZG!T1o>|Mv@=57(To%WlsTOmPR}t7ask3WkYdN%s+tuht+3X<_{nJ6j^)TNP7JP`-TdIT#4+Ju5Wn0*az<QU<bBuRxq(9`wje*=~4mEQ-n8C6NRx%E-FS~!`wxYx0r%U9LECNU?9r+pOnOtx%B_d-n(|Sb!Ca7-}5VWD<c;v78vnJCF+oKF~$j9#AFy!sT_)-A%n107Kli~kD};dCnUpFc1}4JQ^6_hCS9)B$#I>g92`5hoxWqF|4DyD;y>Iq=Uk7u9(zk*(vNelsvM-f*P81+Uu!-V9Tpe=%4wjXD~#1G1ehz*d=mtcT=U^oDca}~0<~z7h^{N?zQ%yS^A{}RWU`f#7X|K-o7!EKwAeft1_6)E-mROOx9iJ91JdRb#QbY_^HCr8EK2teyywkEt(~iQA4VDZa@oFY|B(zjS7LgBsIT|v%kckR3AH~H4IVz!flSoj`fPi5dp-KMkA5G$EGXyz``xDt4rY|%izUt?)i`NoH=2LCuVm5O-sjh`zO|SV(o1L`D<JGX+QtO4prl++TUtw0tC8Pl4sww|uy3$f_~`QP!|NFYU9ZkJgw%7txprgk+O~v!BxB!mW9lGV^P_4+<i?32<Yy0>|L}maDCxLtU+tLvo*V4NHV1m??<?}Jc;1WA+wOi6?1~Cs`Ur>y$ljMj=EPFvjk&G9fK)}=(1L4$Wg)Ya)UI`Q@JvIvlqEXeJtIqR;xT7p2{Y<~_|t_8LZ*qySZ(+Pl0Q+!?DrowoHWUVcn4m%pldtIieT+2mq{636+%@d9ke12r_z?=c?YCTS>ggDJ7`GKp^YIfPRpndnVCpsH3kbw*ch0iqi+0}A)L=wJ5dg+UOc$Lb<lts4UTOFjQ4Gb)~@Gd>B2EF7e6c31hu+YSc0I9tA+YXo#o>MeMMhSueXN~t8M(R-6z`+vjPx5m5=D@6B+DNv;}94^pWI-y{W5z_aqJaAmgKLH-ahVw9T8^3#c{9^yuagzl+6NR%4S5FQZR6wM6s&(WgSz?9t&WXtRh@0!Bq};Az3SVDnsr3IZMP{_}=Z`s(&5maB&H@VY?F>46^}OMEG?B4V^`MEEKzQO>_z{xXB=FqoYkIQp;&zEBxK#CCwVHQZQ`24;4~@?yDR;+)bm%ug{N>z6Z)mxplyNmo@fz*?D55ZcBUEUFaoG@B_@UKf)l<yMReyWh(yKI<~}Y8h>)Om!$MYMX#JZBn<|Zibm)HD!d%npvusmgmTy(CTX^$-afy*N`q{=QHZs?mRn!zM1u^tuuf@hR5xPx~j`-`o?ssSgBMml;+%0X0J@AsUS>n!b!)%%PUy6t31~=qtCnz5-JWuP@(08bX)^*UBs*1oM$VZjh4&CZqu0qS`>G9fo#R}*A4?3oVVB&4<JbRxJXitSw52T24rI|EQ0@dMJ8+zGE==#D+;c^p2lg*Ud$?9mpOBBlxp!RQ7-SWoa`o((jNoS2Qlf^I;2m`?SAu(Atf67?w59eBx=0P4drlkeo(HBVT-+6_&n;x04Qo(#LYxLvao$xB7GSG<daP@#DEf*?RHJ4YW(g=#v($PX>I-1?vvk0D-KyLE#+dM4Wg=GWCgb%=rESRR~datY)`qOQfpWiuKtOpa3eJs>pc1)lI`K-+sFQHbY!Y9GCDraTnjm3#T$$C{6*%K2|s2lb@dh21rC(GpCuYrVLU(+>Yg06NMv^oq#8~1Y;r1-Wv{O_?<o2!*FxREJltr0`GD^vv~5euzRRKri3Mh3!@(M-BJ~yrtKMl>BK1~3@Qy1^9bW%jWG-i*SL7~e3XXoj@@<E=Et_>OfD&ayc1pp^i|zJy)R&JH8};5Ly_AY8s^&B<^74<HvAk2(GT3LG);bifSv&8N39oin3PSRuF()G%?vg}Cc_t4-fS-9jmO+(4?BVD<6w>C#ea5&_&<70XdGC5!UbjombMK=^t$T=0_HJz$%0zK_aBxWN+s4yYga@Jn8d`ZN9G%*QPNZ6f5D|c8c%)&oCIYhEsCZB>h+~3gRW49c+<R?Hb4XnkLR1HAQSD`8rC+sJh36&WcASllSPQ`f1y@1<XlBFXj_Pc__rsRW8lDI4U%WEb`Dx3(IXzWumR>OX9L4Zr&gL=43pWBxw>e_8n!$}EIU6i5@O;ea3ZGQ%hE5Gnb5tug3I~rl3K!G5e;w@`1^_OL;1L7hZlwUV+ff?{m@G;9nGvdH74X_y(f0#y6k-QxsZ;>C&=&a5L|4`4+372viO!D#qK2g1XA|N&(ckbmL@5Fn9|<&omtZRn#Yt7+P@v%)Mt&QyqS_FT-0-|qBghc^c?kTewl8Wkz`#muULZjCpP;`4adOIF5S0&Tp>q4W%oYUcVLrQI?PMLs(vsl87~EZ(N~s7uf{a2ZxBGPOjJM(IrT2(*P{hj8d$G8&jMAVTMALzv%Zu4@BWNbfDaC1iZ@N4~Gpb%d@99mi6?Nlzt!I96v-!ns!Hr#R-MNvL4+R}+eQ-M?HBpq%1~t!cBapThh>CAU;)T*bet6Z!$P1-~)1{g#mx2bTwp=NBv$RyI6~xO#s--~7X_PIrp+pu>(B>q{PE3=YX}Uh+6Crs#{Z8RQf)T)hB{(ts1AI6SAxg%O0(;r@am5O+CUf8Y`NTV!BaZTsd?p?4T&aJboj;F_lkse<cuWUXfDBJ#5@v}HuB<t*<|V%4I!~I@{pV4K`t|qhbdtk|kuVyLcoEZx&j;b9fLMlHa=Z~T1nbq+%JZtG=Lxh=k%dtLpROEG{CPgg$tyjnQvxl@7q`<n>!Q!QdQ@rvbmB8Xq3VUDT<5v3(DegLN*5Kx&bb+WT<tV>(lDFu%`j#MPkd*K2I^Y%eBa9%OBp7XN&1RQ1+wVW$Qxth$47=wjTR=yC#EI?i?8;ubXc<>xWSxpYXRG4C+vvZX_Q`4bH^&5$E(qs6F(a*yfr!c_VJ0rvEj+l0N>mQMcIH)(8uq27I-k-$l%>%Y#u>WW!?LNr87oiC)JT?!`uA$Cb(|?ZY}FJqq0#b`Y1S(->sQjF6GPlyEP=R+v}qAfwwa;N!G4$w=0Zca}8<nH(<yi<M8QyL7P|5z!>7n#|A~ZUyG*Y_MY(o6lgo+g^ar_03a>OWFsn+0Z<Z>-l6_cVfM<=kQ*^fznjzV@P@~b5B*#nGy{(HdwOmr5W6Tavgx!~izQTt*PZwogg!W3)Yf$VMF_XlRJgf7jC&wV3zfDMrVW+!ChP;{MgVE3OX%Vy-77vk-61)qzMkH^ys48H`e@nkc(e80Er|iU=r!1)i=EYlD&&VddsiOFa2|j^?`hL{R6El{NW%iM=AU<zmo)ifNV|FPs6v}^twyH6y=+ov1vRY|?8nNQMh~I8yPFvt?CxA{Zrz86_*zU#vC@F`s4ehZg3sH&-v&VI*5$0WDFA$-><ZEg<;CuW;zcy{koWX}iZ`x66a`%$oyWdiYkuhjKnYyw>wqgdtJU_V;JZ-~hZYhj(8wq$x__jcYrcOU^x8KzOa~*fm7!Hb1)dl4Ol>)LR>EAI-k`;DZLx&mraLLFfS<0Fis$C47Z%+b=&hXhp~SR$KsaYA)zigF``%#x>C8xba#_VOizr=Os+ky=Lo!ziSShQHLJ9IO2utLPvz6t!lE8L)Y&-xfd~`Badq1hnNMC=|+PXq%O2LlBti1IGXquo!SJzs9*s&91aGMZo3n=UXBQR(&xLc<Atju&)QO~_yd0I`T1BRo&z@#~xw|I&(4{_$;4|;F06|p_Utye)2!rtxS;p#>+$sjr&I0I;HMSByc!+Q{<cR;8Qucz$2#Ei(aF_=uhDdQ`t-3DC4*B^?lgGq!QUv7Q$F=JtX!BP8hznduT7$z?M^UM#+wIz%8ZeDNR+1P#jq({3_5#sy&E2Ld6KKvXtnvhBC+qEQQIA1BA@vz%Ian%7~C0^60J8_EVfpG&NDXO3_Fe9)=N40g06KcQ{EhNkP>0N;vq#9US@&xD;k{@gj7~9>4--|MWX4#>KRFBD4_*|*9<YtW8kLFlHRoZdOu;Mi#mV#zh>Xh*YvSZb1;4q=+@zc@Kw+io!j=lcIRP<t$&PClp?I&+D1EDffadu(fT}~Z_^~Zq~3g9jg68B(vv`)bafap$>L;kWPqZxR5wwTC*u7hl^IZ<~)r0+yg;A4<!j8Jnh!)vPU%0p3K^nZcwOBo3tbqsrzwL{vo@6AYvV9hKoeRHBrKI-fB-}K>|TyNl2KbpFtO>I7US(kXmaqj((CxF|?12rGD)}Dy3>E@N2KRgzr{^7A;(f2-j^uuGpv5Rfm1vv2918H_g;_e*?h4o~+3(<*uy?zJ$I%$H^<3BteKO%3FkO3FV2dwiu(<%6wqJUB6S8hfOI__nk{W3Qr8E~mf8F*G*iU7S-OwDi+b!qT0fSyjx@Vw(;5$yTsU8#pt6bn=UU*B(jy5&h0%$=4Lb}DBd8bbQXEFGo}111Y@?i+4i{Yvi(S<VNF#ou@m<py6+hCUFIe}@58fdjChvU7%j3hUoXTU2yT-)Y@`gsOc!5kPxT(x6O(f>-$6hfNX~oA-XB41riH-5`^xlh>_eG5Da`npT}@c~Jt!r@a>LtgFR>I^NxT*vL8@&saBcgx`{@cJ`;e@}bL7DNcqVMvGXg!Nc{a>d$LYuXEv4EzS*a1IDq%2G}q5W=&jJQ4#Kd6%g>T#cG9>M!Y$r1U$s%BGNYr0-%%Z2M%l}{eZ@?Y*OQI7B7yzw_L201zo|yVj`(O-BDjQ>YZ^KFV_oDELX64U`#p9`#`JmWnY`heMy!3+f?q?m1Aa`rtdXSL-$N9RxXVSBvYF$jm@V`-{V$_>b{y(wdZ8j%gP#Pye|eqU;D-rs&?3Te+-2F_Khc0RgGH^>fo6+pyWV5mWm={5CH8(zPpaZ7tOJvu$PX|`{yGfvA_?AXD{`N24C)t2h+#Ez^;noz#NHw(nr8-XwD5I9$p$Rh5-=GG^&kaC9R2U)|_y0y6ozl!SgSpvV0;1PiK2rg+j|%x(~hz-BwQnIVb}xAv&libmV5I3`*LTyfxjJp(z+J@yFs0o599G7Fti>tKtlWS><HeZ$Ev34@UGbbWj|gLvGbO@xfLDv++!=;!$@QgTZ*lU@*uS3??!LgNMNw4E~sm!C+^M!60J{2E&ZOU|WJb$QXk`#TX2>Wef%xV=!nj27@8Spp$+m#vrkAmoXTWjKN?##$d1wV-RXpABE(~eMy!3+f?q?l@mzZU@~Jcm_!~26B&cS_Oy90nK5YFctX_<8;_^%Z5vOh8qXLE?wc_f?3^)3ENT<~!OrOVU^}`#ctE;7sOb9O0qFW*fUXbjo30N&3tb-!(9*#ex;~gh*9V`Su6NKE_;3n4`0RAuZ`C`n!B(G*uKTUxNj)5eR=Ra<YxnVH#?#>C*(HFs;E{$e=y?z2_SQF<=56oR&A;D$a@8#^lOOl~J*ebB?ZxgCFc1?1F(8VhholNeT9YbpMr{Z#tpKR6x3{;ob;I#Xe}*|ZkiyBaWOD8f*TKg(tYnf~BxmtgbbfN|vYZ;0t)%57XH4F%qs?zF<9bMU^sn!?HlOZ3**5JsESqB_W^Tu&PFCKB`xX*-_rCoxq%zxm_<?uy55V~4i1Bm!BXgKRL<8-$uEVGvI+y5LbSGGcFXe)~B-ik*ueCPx5x@yE_d#N}liwdiaQm&X?w5vEYU$yc#q5nCmlM^7SFG9D#RhE}JMXJ^B6n^(hgjV_9f@ccu^`+Eq|0eqow3=@9AkfTHmR9U0l@ikt=^DEKFFx)GNxg}cBn24vF*Zm<6Op?dQ#8k35Ss8KZC&zvV({wdZI3aO76pv+`7^wF$vxl^b<Du;W2_x0XbClw59u(s()#N!ZSs|042j?PW4i)biQ0&u6v@?V##DlLWYBx0KNl3Km|B~|NX>S2td$@Saz6ta;CImnpjN~MC5D>4$;(b`8{Z{P5oDSeSy+FZW&;NSXFE4*pDMonr5b3Ph&>#bpXby&*m7*J9w5LBI6_zY^BfR5}cEM^!{`+o(1RS947w2`{N;ID;vxGHL`3Rg7M2GF@84F$Hw3755TV3hUpWB(!waO;^56_ty}{?(tRN3CL~!`m$z3p82xYk=_$l%6nIL$&h^V+>FO#EuKb1|wjbOI4!ztfzCqx#A#q5169M%ZKzr*O3Xq0lz-TBD#>t{u%z^t4k01uKAWnl27zi$Lz6I(o3hups*S0%-rT2xX`TqZEeY?SI(Vl5)-zgj)ez!33v(Zzae|!fGF$bl&<;jUtZw`-Rf$@oV<W2FUE>@{tkO2f_c_{S8#M`G5YlwfcIFR!K<qv@~c90w|5KA4S=%kpX4dN=;n@GXYy<AX}j^g$3<S;s*%bGF0i;3Zr{_h!FN!*AmGh@3*J|@XZIN1-e8o_>Nt*E9lBv5hDK^WA4pHGKRy~qDhrBH$%Imsq`Q0ZLdQlVCQZ@FA6$#^d9Sl+<WV4_xA&ga<>J4=S>GLL>@MEnxBIiML0!o+RyhsY9pGQ(iB$Dl}?g1%r3@W42In>q)+kkKIQr~Qz#b#8xN?SPwuQ%8}W>Ymah?#Q~c8E7}xXB9$wyfDTH@MM4oigSH1pQd-yeKSshoKqm@7U*>f^fDO-_cA$df&H|T`=@wG?>*b3ym%?-wV*2`crI9PwBwki1ILcx)}U9t-tnu;4#%~oOoBoiEG%l6_B^e)YV=uU9@()D<Q_gX$-)m#t>6J^qGI&ZdZJK4EsNvU0N%8)B7P-vs0e+C&rxJK<T)Lxlo!gXOV|?pPTM^RYMKY!ad^6BEU}MXzcyrg6Qf5(knP~S%HV|fYYr>KXQO%)x-MC5&QiQ+4L@)SbY;az^V*tSc8BY_tih+9&eZB=R^=#)290ReR&#2Pv^zM2{pwKB>C^DjxFBYriRx7`wUts|?4H8yS?Y`3QCL0Krg|=^Is^hvtdEg`Ie_+CF?1gxM$y4x2wf(Kn#s2qtmV+g7ZcDy%i%ufI%^r7!TkC#bsaPv>NHdhUY`J^WCzthCW<V-DEF3EK*-LDGIy)e8CBdTExLHGE}oOcp_9($=D#3(3WnI1@lrwY^~cMtdsn2Wr@Z?t4@wHZ3{HZ^gU=|*NHf)471IR@v%R$)R7`^C<usk>r6a(2QA#^-)={5!Xo|0q!BSdq4B)8t_$7!%4&O$1Ag=@C9#tW64@XArADK8gIXXgu<b{4IK)zELu$~X3X0Wj?6^>Vh8{S%Pe)#|`WPbutX|MiX_Y<<-?>>4U<h)QSSgB-1XE)`^tFtJz?%Zf?ZZ*I73s`+(R8H-73L6ghl?;D@Mxq~!4fJ4V_u&;$-qHPa*&;4)5#x!<zM^SAs<1cjcj?%nb`)lv4o&IcrG@DF_2vV#5N&;MTZT|mecOqe_x?v~eJx9AZLk$oLtMGu+`6lC+fr~~GOdQQ^&L1XNc99x0rm@r`pJzz>Qgj*XWoD-D51Go?^zz)#00ou-cm3OAOjy(23e%bkn4e`^Td1_n2e>ol+GxB&NoL#r^ZgcUKp7;J~|ohocy@CKr<w5#)c_nllE&dYs&2az!Z>cE_C3IAfxiuN<wO_R?*q}#HrEIf|}!F6BCnDILO&r86xvTNfp*1lU31(_+wndhA-+{ZmxF!VLJ7zcMIr=AbT)L0e-@Qb!HV=LDPG19-$PWI?SsQUDWVo7FF0<d0thi20((cMuYHjZS@xcWF!ch)q0x6HVNUVK=BTxR=Vh5X=qm*Yxl5OeByqLjL|%W*&Ra3hO{L%^w*-^RbSBpF8$Q64xRcJ1f^QSWGaOvnPf!*$WV$E^~=4-19LNlxw*BOnzwqRSZfq8R7tJ4c&3!LTIvpl;JHv<oD(D$bNfz909g&`NR;D0`ewZPQXyCO#eCH(?2m3HEET(I2zjMNf;V~Ji@Cwj|8cT+J)BV`uD=1tc?L|~!9mFk80y4Cdkbnl;Dfve4LW9KP~6cae3M)2mKpjHt997VJ#n!4pjt%r;V@Jq&Wt1)5VC>kOI+DcBPObO^VEOp6TdRRg!hLPD*gJlmEb3(uW%*`4HNr~tXEi(r^Xc<;bR*s_8a|+S`VXwp(m~&gY#4GkCQzQ+K;dh+26imSZ?hP34n5O>ZRF!qcBk<1tg>Xn4_X98AXYzrH_D|J{U$wLjs>f@dG}Mtkpfi?ezcfSTfWB;RE|;DM_rsb%#3NxkJ4XW8^;YkAT2UKD@woiMK_gzHy_dz=|tNw78QPiy}KP$_jQMK>7xrf%Nq~GwI_$`u|U*gE5wO|34l4uSo|7E`$l;z<~*&^4$~l4n%|oE*z8^#(KC79JC{XjtuxzE#P?K)qFKbNQ0hca*+fA95D27fYHN&M0z;D=;1&-Jsfy;dN}Y*^l%_V4+nk}dKhredPaH}Sn~Gt@Zd(u!4CXbI?L`{J~DZ4l&&p3@Nbtt9fV)4k3Lpb!iUj?x$5%iN@-va1@q(#Etyzdgr3--{jfipeV7m@X&(^9BvWVUzaOO0^}&v+pN^>xq<uh#{{f;nsDAD1N`7F_C&aXM2L?R?tch>BJ|O7RVA$Muzl2ve_oLp&%h9&KWakuCbjqCNfx#Hc8lGN6{xQB}eVU>UXg{`r!47V_70@9zYla{Wc>Zi~^C-_)96>y;&S1x_$K3I$hT7DQxm#4VgI9HNctRjZwV)hEmQAi95->X)i)2xuS5Sdu<J$0piOL<KYqv8w!q!z#QGf;xSv+^OhU9vO>OPUV?+`9^j<nrCA+r3iWuwAbaoki=05&-5Ow#fhow^W-W)Zdy)ojP37BAzrv8*d?O$J=gLhFi_cCFs3JUEoxsM3G9o%5sDjBx^P=lU2|wZC1}ep5Aebjjfm2IHqCF&2V<9s=zqgfmENH>qAH?IuJrNNhK$p4ToR(dqMnivkKsF0ISeSyAzFEW8oC;}?+Km<g`KV;ag}3?M3;vBD+{V%!81?EnKE<S@`d&Iy}<fcg}m90!EEFA4)X61_~|dRgFvOdOU_%s+FmoHN+aMkWRbAdTYOFPH0>`I3$T+#4dM>Wjfto!RGG^A9l>TxKlMO5a|+?%-(K+v@wnWA;Thezmk`YzxLq2WHdxfe_dc5E$6&MvP~_+od4K(Sg{|Vb9>hJSts+<HbCG*4F#>*LuK@^;udc#B?~qlbwlRAkVTJLxeKQAuN;5I4L}2a$=R}m;fr7?DkG;Yb|O%T!ZU(s6r_XpdeTP2~3bB$4oSa&=Q<6&)K+)u2ag!A*%qRL#Ynuw|*6RF$tNxYhWWZ@z&JXo5SO1xAEoe=GPyJ@u6|U*Z-`-Gh#>3LgIb!43Kb7j1EtZ9UC776D5pDj@i$fH@39>$7feTs={>4|M+3F`|z@8KpK01*8ufFW-%A->xp;@VcpR00|tZvz;|eV$f}4YMmjN~EO!;ARLAuSm|Z;Ms>=*X%cp<&@0rOB+M_pqdY@pAbe=Zxm}OX?fRB3rTe(hfLx9sO-?&af!QIDCn(uE>Zl$Y`BW>@>Q$5>Oj$59^kW$YiPLiT7CYvirv@5F_X}MxSN;yJau(@fXUMAZX{gfFP>4%=o3=<;o&AAj1>YOSFiDobd5_79j&5?0hqgG^7o&{}zEiZ_-vsqjY%%g+BI)zL@<2yD!G4j&_c?+bnV%T}<!II-3&PWRqlc?9mjj|4K*dETr9tw_wXML6FbKHEdGLsCv<*8(#2RdPlG>Y)`U;qi*%2IA2(_?#itfXQvE4Bj<d^~p^nkAKeb8>2UYHY-XLo*KsI<S6zUP5ZhO-*PYo^bMrj$9}99hZ@tnAkd)1b+!9fkHxNAS+=qOckm;l3W&ScMD1ub_iY!PAgi!BFcBFPI*3wzOMQ9v0%&Ce0Wv)8Ov<5oTi!F+;-Y08~Gs#-niPj^(14Pt|p}{LZwVQ1aVl5$oamP?c4_G*2A6F<`=s=mw$M?_uKE9->kK+-OXTNPPCdO+de0}grJ=00jdU%<T*`nRW?S!6$mgJH;h51Dkt7Fuicm3$Y7dXX>^SFMIbV(6JtO+l5%@PNG%`}14w5>Wu^@Ay8p1_7?WZdG-CYVihz(lF+4IhJ~s6(nMh_Zz`@5i?Mww2NCO$SJOhxn?51fZWWq{hVw^luvH*1#3gDvC^eVoNYO_|mtWek1TI}7#aH&tWyYea%J*}WLKgE?*oBylUwcD`&f3IP~=ZD7@NMzD(Y|38z@K_F29FVt03zKgQpBg=07#Sa)oFsR*w?<D6k59epLhQ4ggIl+G_GLK-tU1BH!I86j0b><S4v&x9&Dt$K(*Xc%2g%k1Zk;P#%;I-D|D4_!r`{ePowNxvlqM>?P`n7nu~MTBm=DmDd0#wV6*xT;R`#Lr&QpnC29SG~DG7)?mwE39g5<!WwBT^amy<9s7^YggdfJS1Ms=Tlf}c!j(LDro(YIn;II)7HbkGWtz*y!?%`a65va)g>=Zmvt2y|9hC^lx#$`;blT2|Hx5S?IWrlmtEW8TyQ$rv-1R=yy<R)Iw}hVCCg=fezubuU#eLN=Xol+8=*?ag^Y19|~0U4YtH{z9m2$A-{OyNrNX>Q;2_9pY<_xoxq)xf0lnV4}^%a1UY<5ob|0(Lg+gBq`;Q`Xr@3QXiA4_?Z)hay|nfwy}tCU&v_;=!C@@ub4fsiW6Q~IkQ?=nFW)AWMcvX%M{_5E!nRTTGi<^TSZJSioImM&EO~}o;pa)-YTF6sT7wKesT6myM=7Gh&UN4&v0mYi67?!(LVe#BX(%$v5pSFvl0NDRqMUoGdxl{RT5lzycoF&FID2rEZll%iHOc24_l%tXrum1fwsil%NrX2c3{Xs?%7PUg)wk=9on6%e2C@6M%p4exO3{+sMm`i1BG-18K})tHDl9WUuj1snxJ9a_SPCjAN%|(V99sCSxXa_mdPiuUg%wO|7mMW@I~J}1y3|mOvwx)NP<7z@qEtUV>9o1Hcfyf9OkPuJ2(i}k9po_4R9@hAo%daU%e+@3#v6iKP-=CXJ|*A<8~M)X@H@-Bi50Ff(>2qGO%%mPab+gRRf<HD}B;F*t2$|Q2LJ~QbY$dUav?rb+)=pdGa6{2G~Y+PCV6c70UEw{lg-y)V?HZK^%+96pO_8Yh-UzZ^a0A1kp5WpP8+2c(L{?!KJjvwXdU7KU=JoIwsk61FsITk?gBlhX>29_Zn|boH9ON-BHd5#5a^;lP!=zdctdUNIwEuhrEhO(xy~L@|H7!kOL`Px#=!&Q|p>pg=8L-rNc;4Dc7Ud8K8eu!zfsFMHyQphUQbB-mDKF3?kytH3C<AFXe$u+8Iv&hWz>SYZogO+U|3m9Su`n_i<lc^5(*&1Ezt_;l3Jx8;Z?gV8@Y|PBtxk5_A?~-<oz}OkTZBE0Y|?Z(3UW!%+x&W}PqPBb_4;qBFKO*KBRYVYCaON=9EFKKZ)XXoE)eeumtc8%pPHCp--rR{<Gqm{iwoNc!UP0(ZhSl@C>}L0L@_&!D-aeCHcXlC^4BQ=gcLJjq&;s6iWh$)vzs$u|J|yg0BXXnz)#Iuse7#eG;=Di$<spl0ojBdm>%T^Qz5QoM(49O4yh(Vn_8WUZ2s^^s)=WE?2C%7*X=_Tzx4!FJMhH&FpiQ8cYb)E%X*sRY~`NMI1at_CZ-7%|W(hK~>tr49}GeR~tF5WEnXxgQ??L<Ok*rzdnD#B+sRzl?kZ1}Q`V6aIX&)7nx|JMg|jB}SJuLCJ0aW5c(f%4p9_Z!XQzg+NLIEQ6TaTff!(aLtOKi5D@g^)<+biLrBKuVj)?rE35BtG!P)1E601`&^EI*-+qCrjNzm^#EASnD8aC_)!S^sWYGT?|pvVyzvaXBvi{t1_OwQ{#?5bDdW)?#ZB~1!69Wlkmk2n>C(hW#&!t%1Xas9;v{Up1E~*Ns#P1M*#=0ob7v$b3>K7-PA}KyN{fY3rF^D*+CsW<MH|JMz^ok<B#u!Eh`|!|vqFBI2d*TkRO8Z8NfqGge)x|(eTHI`F@U8s8OcXWo-qrx0HzQN#dD=XaghwLF#fP$fC1<5D|DGN7IU`K4*_p_##4*qyP#nMh=wkgfTc45Gc{R<Ou~8%y;j`}F~itpU2--k0?0Uf)Go03D}-D{={Un@#i&!AxI!W8Vb$3Lz+S8@RmWw3O-xjL-8QfXGgYKrBvqN#Eay7qHeB)#S~b4c43D9We(3TCw2-h<dTEh09M=R^?(`1hryeM*ju%DMi!Y0%#K`748G+f6bJ1Z%=m`QpjEFsMl%5!Q+gv4Z{0ip8-frSyVfo@^f*@>{4*`(B<PKox`(Do5nW2f8iJ2su0U+Npq%qKLlS=~(2qjJbhu_#iiZy&g6m+muF|EOD#90c)!%m>7tn>@0F0?_0iU$c0O@jkdS5{=mF9L|>ty2?Iqa#ydzmFb&eYEiA*h%WSJN5B2japYPEUm0=8up&G4FJVCS{I^$0@UlLhL4Zt3di0)b$s+>VQTo)>!VYJT;E&cZ%^_;wE_R~exSeX0I!!~YWK#>i$}m|R_HOG5(%l3=)|DjBZp5QJ{DoMI~QY-uFg5Sj3VlF^F*jQ(+#0tOE!R6m8x;zS-L{0^V;=<VxlH>gnO|av@hB$yj^$Zm`hwL>=D3tDVx}&Y_2(#XKQLVnF_GdvN+C%TiWxT$XhdGihF3-WdP+yRX+{UpKX-SmkNqmn?7$GY;@tC^To<?N#0hT=U00y*fi%{V}k2s&6HbwZk!954RR>L3n<=U?2t7Aa&pgjB*o*aX+HR4GZf8RhsQx@+aHW!$zuk@Wo}(qY)pwPx~=YztQ{VP&HU3)^fOKyWddyoqqw=%x^+3)-MI{Y&tQMFqevr{k`*<SMt+hgs{GzSM!^uT31*bGOZ64UA{_Tt8_lbYqbJ{(I5l+wRIn5^9WD#>B-!UeNxdYzD#2Yy_}3ozXZOcbFF>f%FE&+tNS1^P`45Vn`Jnj^4<I#AwEOV8)^}Urqal7?7IL|QPW+sVp9)Ll##9BL57Gkc-MlU&d$7qz&SedgVr&LH*`IOD3qnpT7tlms;5v!W^HHinSPHPIOr+*KlvD_xYKml#Fh1A6R#{u9>#tLYKzx##F^2c2m&=v8f-DF~32vNGxRNOxbnr)+BVwsm5^N@uMX?sR1v?k6QUV3Gp7$fuUK+(bH>FF&w=0S#C&f$zAG`xpHeD&5FI5WF#k868X#qE+cC`!-uUw7x*8d_sjl{ZxqNlY<)~WyaVe`)$#LPai9Aa$pCs96|$7w!|L_zUZI3Ui&2=2U})(aq8unOTTsTEqWRV2kLqD@Gw#QNfe-fp7{z>THph-rIBs|Q?%G?x{`fk1vOIZN%e0%{0QtAiofU1Uv#RR>8`LW%@6=8hZn)Cvkh=w8j7C#Cu~?YW1`l#M@CTm^$*Vy1k+n`tZ@KhySLC1jdm(=V={KNA-aUblJ%L&C?jcP1_zJ*(cAR6Qo7AFJM<R6QmJ601J2zsU;itus6(e5g{uz5R?I4L+th&pPQ04}KqRE>x$(<~+xAF~jYe3)ShcIWL}+Sdn(kh3a_C!NM~V=4t`c3*^(jAU)d8ph70SKo05)(mfrvFFx(3r+xBiKRq3wr~UHjKwFg}UEx!|q!nS9m<Oe}EclbB7z`f9VcrKGG$!)x!HVVDe!3KPI;OrESgdPF-tlgq1q_>b6K|O4BcJXi>w9|`%D@UGAm?SKy~}(6oD%ZF9Cb8-&Q3z~%6sVoAVV#9(0s8C_hRxwXYH?Oyou=@QIv2~2q^9oSU%DcqBSgKHYzO5Dw|b&N`@wu4T1X>ao0;hqSKpL@719wTrI~UGN^Nvdr5~WU>y_ZBiCy<Sf&hR!(mSY!*Soja60bR%3wZ%6nq2uXb?p2eAEXqi1MQBD)MzMbkJGb$<4fJ(RWO$gx5o_gp7!$hnxr_sn~3F;dFU10IMAa!v6oq-x2)pr|zev<z}#EsyQz7wn*FjaTbmb1j=`lEx()Q+W!no0YN@~5~sr5|K2B?cpZOjOZmAQ^ds#8D1!rNOnilg88_`eH~*3zYv{G!!u0ap!inLrQzu8!%Iwt0=*g)B#WZg;2{jTLN$ypLxG1Uby+QnhUa&}hAfSC8Boa0KKH_vF5NgFmIHcEN1M_OQU7#B7)0l?L;CVyhXHqk6C3{d_%>de>dVE54a0Yo(rFW#>x1jFX{pPQG>su;e3d#N^0}AbPnWBZ~`60H#&f&@Sy!3l@(!IZHvc3HA2H28FTFq2kh?cNlTv3=Cd_kTg3wzV(!8)o~FKLGy2gO%w<um0)qbqa_8$4JT3#cGHKC7XkfXD<lGYgzk7}!|>ODR>Aq%VtHD$Ev_{MvGcSn^$(Axj-f0xPNJw$LAR$4vSUkKYCNWwJb4YpvbJ&@gu%_$Vidv6ge_^3C`>bPFGAF9%_!@B^Z?UIQ0yoQhuBzM*EG+=0lz5qjt8;uBYz&V~3!Q%revO;OLktQ{~*Qx~6~#i1=&i|Rt8JGU3IjU+>HdrDIYP{<OTrU!K;{)qGbl=Dl31mM{qJZj9QFJ>_lM?9n%L@1_Dp|erM%xE>KmRk5Zq{QQ)Qg{~Wf+oHYv-*{4T-AZfX>)dU@#_41z0_c*8YSqt1lumb{)o+ssF}58vg~Nk#l_jP)tckPWBLi<*l5V`7LBebc3lB>ohJQLW58q%k4#ORnw;_Rjx`Z#qgZF%tmE@6K11^x9vuoU6~gy6aCP$K13*vjGJ{1-vaRGaivg0iIohStR-y{I(dJq(G|UpkrnE1D3a4wO;<>r%g++b27_5q3{QyG0onZss`~3Re&8O065DX7Rf78Qx9m5FiGF2oC`7|3HgScJmKx$jxJ;_j{1@%)F(rr}4DpVKi?cx;kZimA^g@H{kO{Y|nsTt$q?wUHGQEqG(#OAbnkZ!14+2mx4)zJhlF@dyqKcVXd;?0EmHQkUG2Ssoegtnb=%$6#Zea+?kMLaDigsCt<BctQvlU`qKfBp3QMHWi{e#kIT@D&a}xar%8!knN*=Sr7Eg$^$_#5R`c!1#K4y8#cc?ib!hm~K+~FCFkey~Td3cRGBPdg})Vvp+Z&cvW+ecMST)e@kfkL1xvRUJ%-7lyTQB;T4{yN<B+eA&Ke@K7Y|(<`^ai=etxB<YQ6d;NZ54v%YeArCEHpk8wtes%c0%XZ8)-mkiu$s3wNNhFwuN@tHapL2^Lt)#%sz?G6z=i;S_Qh3#RV9v@H1EOa4HZZB+H^B%<hQ_*WwI2skUX(Lh*a41#~NDvTQ?mM!`|Kw)0`|ty0cJR#(d3bL$@54nVUTNOD-MaTFkT_8@B%i~lQkril%i{pjZ3L2R1g9}3MGLBXqQ%n1Mmqf-)_e~tVyj|8-%C8=?<E}Z_mYly+q5s3)UT7wFVNARS_u|CUAHWt)#r4jI(rVpZVJnxPePLMqj&b;GYi8KC*VD0RX)wmg6DE1OW{!@$0W(6^Zv}(GrsDzxmd!@4k!x>_?@bke+Ah##s5Vy@Xs$VEH4yJmzRpQhM<KM&qfdfBuHr(f|z^!<AH+n1I?itPJo3~g9kB=Tso7DOkP+w)>Z)D7+UF)=T{RPuxh2bWjfg_=fu=r?8AEE4^)J{iLZYnjy+A;xh!i*(tLmR*vQ&Wjci}cj`{|{m0wMm0X7q&I57&bI~p(8v0x^7Uf~m9+!1_W{S7ik;9;0cDtbHEy6-<D0n&O=<JAb|%eN*+-#$K3I5s>v8m84yJnS&2K6V_2xIj7NLkT3>W2i%dkF*`5?I`Eks%OM2X+fxdS1({x?q%>b=j86!vZ*ZdyEOJWDvWoATdD1CUt!69N$cgAL8Y79e+7NX=KX*DjGkmrg1L9S`RQFjCbD1#1&*%QZVSR8=*Ml9$ro;&z7@piiA5`(kNSFg^IkJzh-oQD$#lbzEjc7;WTJol%&6#kEEDwfyIc(|1H4fnHw>wI9cUR#IuaHt)6=0m61`ku<JMd`x0)jCan58yqaa}ci8GUl4S~fsrp$;dn-cH^PDu&TIz=iT&NsE;<}CeR$GR){kR-2k&%yk;qG=!()Z5BwDg38oJT9}5RTI4)D`c}l2wl&c_;Kpg*zwVJk!_@xVe8wQt%neC@ZRO!Cs#oY3wm7b=tj1bsLG`v$SmL=Qvg$>McQvaJSI(I>)x8&TNzaAetf^R{*>)?y}zR7cWa^`XpL3Ac*g|Hn%MAg1wvQzMI{}y;%Hh3NzjiV9to&|sSXkp^U%xx*ShmzbL-E_OT(E7%J(g&jgrtyeYc%xT)t{vxvnEs-@a~-h|!TnOh^~f2>m)r$4pml<{%r1<#M)rV_kRR)=xL&EgkPAv_kuyy{MlnFQqch_7B`h9Nu}*(U8JLGtp~NpN?L&?|}sJH}ctuS&%-xe@*F3q+(EAWw(P6v@|Cu2$<8}!tm|853dJS1G>7r&`Ge6ZiB2X%#Em91Jh?n-({e>J>~`$K86*rd*o)jaOUVm($lj;7ImvrjrtygonakV&DX@<3*?V;tpeL!(a=ffefFXRB=#Yob#N8KO2rVv_6Z)?&{#WUXov`B@+9IagxuA<a<fauINg2pKnARBefCiZv%*KKfD<XXP0B%cymAh*fvh_BF2Oy(F9fJLK|QT~(G52e5W_?d%yupaPpHvgPoJBS-e36B&b~$nSh~TRTSyH3zy2Xyj~O%eT;Jde$h56(03wG;1gCHe%Pe>+R7JBG&74^?UghGQ_A0;Hy#3TR%%`_9Ua-~!^Kf!1NrLe;M^bVbX~@G50*>c$YbIaNs2$c|@}0w>gmb6qtEj{qt$jwwirsfXF#cw|RH#?y8~iH5LrL&Sur3a6OWKDWU)^=~=@y*e<iv@o!pQJj%9a8GJtkd_g|@$U<7;pF=Yr+b4Nc-aizyxK<rAFpVVKDc-Lr<;bg@0)c5e(?rGOaTztncHx-FQ2#%}A%-uiuTmKDcCET3R+qt<Wlww_)V$DLn3b=&9v=-&FR)&~%_THidizS!RV>ka^UA*&IGcUuLwPZn5>ee>+rJx10`w|1_Art#Y~8S{wnlE4Q~Waj~4Fb)}lh2PIu?Y)aCO$cEA?N#v5yZs0yw|kd$DdUq;RW^|6TB%Yl%{wPNl}e>m94MU1ETbiR>wiJf^#8dmUuJqDf+Dt)ls#Lw*7k1QG=?2CSMuel(ebg-6R1;A+x`V14)ZpMMoCt<M|8*P9-R)*ag_FVOOB*jzm%QED?5(I;^aE}d|xuRiLt%-aeF|uJL|@?wFER3o3N$v(VtJ98Wu!WhQ~XvauuSsE`}iU0J6?JgbDjTlmckowRkBVn%_o3pPbPGD+gMP3B0!(6RS5lGCV%2*ie3#j7?gX%hGrxIFut%3`pA08AGhwfO%IP9*pwFXh)iGsp;FLj=B{%kqQ{!WC+pPb?v$dlx_6qBd}E3InpNy8E0FgB`~hS5ow`Q#tS^yGPo0Evso;}!i!VaNc>%Cm~~eZMdQ?mB6tXlW?3UiArBNQpcyP^qk9*DLZdGId$YV)UMT;nly(8dTeIjY%4S7%ttkFns+a49g;JwvSp=sj^l~aMV=x=5_f$aVSr_GuMv0Ym6(XXX`-qojT3IL=R?@Nx0cC`!7kJ9*=$)p^gQ9`Ww`Wws)Db?MrIP66VnculY<E^1#Q0LJT!j9??f%HAv8mBhW5XQee63V+J7zue3ZnuUrb_<^&yF}3;NvhSieft0IHf{p=@?ey%f}wa)|xNQf}ks^1#xRaYmHjbtA&IiSjSA6_bgPNBtKEw_UA}3IDzWHbImrs^*m6Ib<M75zX;R}XbD;Mz}tjgYfGa*&-J^c-iHAAFByb5QzubB?iH(j$vqIR6v-FZF`4E)bY8Jqu7NbG<++8JS{F*CbCpYlTIs#zat#lbSr6-t*FU4g@%m?8h5Hw*8hp<&kFVoowF7Ti-6Z2ipbZJH1A8ba;j+F2-zS|1SECj>6>gaTJl8UsfpK32YI|1Gth)EkncFy9*nFbA&QFIU!HSyRvmnZJjZiJz>Anm>a1B&B0QX&7k5xtgA*<o=Iik43?^@6i399{Lh;x{?wQ4fYMpMi6O0jBar4X;->R#f;P8$@fc>HW=zSZoUt(EF$tCcxU9%bdJH%^UCzA-U=JfXgB)~y`hGOlK@-8V#)<W|{E@LR^}BNK0*obp?jdmoa=2}V;^hV4yRA`8cd-z|(!ydx`eRsxCxwhq*V3K)SszBZgYmoDm_zd8JKMR@d9@_HT<whhQ#_zkPuCgz!d(WZpokN6m7rbqE*;`=7}M$M_m#Z!yzjTbr0>x)++7M6)(<N-0SVr$#MgFFcK>-h1g;86ZJ)SC`^p!ZpFC?LKjB^9gQ1cqlsBq{rV4TVL$CrB2MxJd8>WA(X13M~YogYd#J+WX)}>x19O#}syWbMLbaX)XYE1ozOK5{u!zKZO>;e3#em?)~96aCP#{7G7uG`E%6z$7^JMxg)bPbI@Dspg9eK=5Y7^xCYla02Oj=g2CmT>wCX_f>$d~c61GF{xBw_w!ByX0bU5^lM~}V6FBG8+b0G03%AVk{v+_AZIpyK2%h-Mm5MU;poa(%x0(>K&|*_yx^#aQ<8?|{xY2~H_2#I&%B1q5A9Yzi7bq`!Fe%Gds*7hh_*}159?_?P4p-?Yq{~YK*1H#Z(?_DT0gP#f)VvJIky;uf7p&~J^;qgbPK%ilR2;K!GyfWT+$c7dVcfGz1yZBDee$O#C*C<}ifGQnt1M1X`OM-%34_1sR|2F!oVAkRNavWF41`I7^H-`Am+EK^JtyNX_VlWg)%@Lu%`d-~n+puETHE)fX|W2pMcZ%p;rDRC08z-e2c1s8PIe==cVt>p6_V@WHmLdk{8TmP*~&m{t=qC;I1UgP4el=Ar;y#(Hk+Sr;x(e@DRUb0A=XP`WZJq0)<o`&W5ZJ;Z{Ri_J9&Kc=a{#c0tSeWi5W0kU7RnUSr)83tyda$Lje<0fu(q9j$JlT30NM!d?QPgXPw!6n}R({#aeLz^da>gWB~v=P&lzzi*pnhs#<KYR@*^=aPjq0u_ne2mVl({o*W%MB}V(s#HpVu_quop6(N@uYvo@R8|CU^0YhV1ZqzZgs%KQYf?}Vk(ZwffedIA5pLo3>DE8}uZJTU2idu1TuDXD$7f~)SoNI9=y=CnPQu$XU**gJls>beWRrYROnWY+sX9YYxX*xqPrG~Qwz_(`(xrWlb5c>2_vTznP#UZ1<4x#P1*)ge9ioecB&9APuzP&5cmLh@q^a)0*!%VM4q*_~RyWd^MkYb-Q^p6&gt(~ix9z6NdK7uae<!f1us#q6M_SS8?=h;=A%1jGaiYCOpYF*$0xOv-Xe)&LJeG&0Wx4zwMZmWLneX@yWq^&z2$Vh3-{2+Qof(7FP2q(Z`O2-9tkN62DNCt`uv-SS}#0=Bd?zWzM!BR+vx5>FuX$iTJ`BJft%%~{03@4xt=W$8wXQ(G}$mGZy6BB|r8J&V)4wKVe#JrHFNY@Oz?uF<l?C21y1312fLHz)0gL2eD>siq9&W9e0RvLvf#WE<d1eO+0aQmPh2o~L_`|FLW5c$p%B>*9+I9Fag(=!TBI3^POZUfI4tZ~mmb+Ov0E|zE0>;@W+f;!TOplYs{+J&>_N(ry2OtU=~iseSSw`VYHZ-E6tS0#p6nsWgL)@o8zn8XttNJeQ6a=0yX#M=92(1nXT9fCZ_xe8Wl6kut9nc!_5u@-!qE#Hi(s)J9Olia%VN%Pywdu!W~ptWEWb5A_Jy#e><Koh}4W_z=>wngVT*ddsGwOOZtj|SoBo#C;mY(&3@$KQHm7|cMh=dsrRFdN+o!w~x$nu<4=x2vk{3ML(C0XrKHI*Wi~u2G}??G5<E><`KPz+9CflAuFvvk5!FZ)=$#S>ym{mZ1l56RDa!O8iKV;1a!d17192V3`x=UVwbLuLq2H(#r(M;WE8J3XqyCr$N^mae~IzfFjr+UgBmbc<u{?NGyyph2PR7HxJo(A{)&WOJeGVfZ}F?uzGMV*|OPPbw+DXtUGLbP&V>pt=BF&&W)G=dTc>7dcFj_b3N@bZ<CT3jEL=fx;T3-fUf{e3VunEjl!%fDma&lYm%ZqNGH%GurlAHLwWrSo{Eij)YUkKaU?%LT`=k{is4WRSfs(HhPEwsHSw$~)+Giiu*{Lv=~svFd3RJiT~CW|z&jIWIX*f*HQXUWpoSB>>(|jp0&DIQQ!mvp?{3#L+3(CmD=vU;Sv}v=H^2Jp73^8Qr+<F63(o0s{j9T{o!LS%=pLvpu}=kaFk71IO7JA3zI9ELu7J!UXTbajJ!2HBgem~c9=G?0tF7NY0s~ColUjE_5ga0LNx*qM0s>(KEUACkTmMQH@5-{V{H;B~rn56c7PIUO)g$7xkz>&@9ZxOcatsb%(|G2x_EBVra2{?WD$eO;9Ea~%YhjvSRt18GC)MS~P_Cz!VYdquW}L7v>()Es`IM-^dtvSc)ai8-<XFQ5{fI^<6K_q8y*WIdHPYdU(c#IlW8<UFuJ9Z2`sSjGBz$3M0F-gI6Fwiyz-6bwp<V$oASl5pFFZRb3a9y~oluA7E=AOKhUS!nl|bSlN?!0|j)U}p7qV^!NX7`qa2za5zZKjprntQx$f^L|$tun&rkYht;+m8=&~RJ@t}&ClnvYfhV7{k!epQHVDB=8ZEm}c#N<9RN>Gi9E*U!BG_S%N^lNRr-KkP&+qI0SOszL<M_?<lF>DJm^Fuq<fti>wIh^a6x6Z@hN<TKI<JWVE^0kNsMgpT2Z*-QY2YyRoF=#snb#qxNMTz{Q7I!}{tt%q0%<yis^dh5}_#&*oFk3?d5v(j{Qcl-CziqqeG7FH(J(MVD$H#de}p-^@XrMY0;%d)fS%_gBcm%oBghos$8X81zbe)vBPxrtia|AKP&-A|+w1S($;eQA^Hk%|~a+I=k^3o@V)Rm}T0%82Lj-C6P736daVyk{lfA@J$g$+4-iVIjgyPL92P^3BncQ^9PeGBEr_v{Jo@@!WgHAla^o#z@WCN1dLb*Roy7p=D+i!*g?QC>51_^m?fw<369LRTti>3EqOBI3VSy*u-eHu&0GNF?MQlsxUb*{`S<^#L2?s=*Yy$<C75RD#s^J`9h;Vdg&7Qg70SvF}nyBgK1N9NQwpVN-hwF*sN62GEbeEOWnE~b|u5j)Lrcl8i)%vXKPKeFGi^YdlBwE;OnP5q|pHZ*;M}FvE}WFm~m@ea7cT1u2NVFRZ{sRV(Xb6fhq4ueUo&A0iNokN76@_yd0V0$Se=n9L<+6!bMvdEMdTkK(HI7GMHfCbSUy|u~7ucVuK17%8j!HU}n;+oh;jCS%=-Si5P<@_jX5IhxP+Z*2g^S&ioMuZX29-4w%7p!D_`XEU9C)N1WH3t-JM1{C6LI4;tD9iu8yP2g$J*qYHj;1w1%dJVN`5gs`w6_q0tB=RVwM-M&tsHVG_Hua7=fXMrwEB<jvsDqS*iGgc47Cr93xIK?*&h9nC3+jW!$(t#Te`;G4X7;9#0-2?=qNCK8ia8`L$4EFYl_u_1}Hm*uF?>{_MNB{%Z-2J4reoK&A?u1Mt4|gy#kqq{(Y%5<4?RDmKashG1KMPLjNj6$gsapv|8t~A!m%*9E4hj6(N63wl4>&FsCWk^$AKc!3cpvV$cK^B!eQ4hMjY$C#b%87SAO0Ne{q8qn=zF(rb|L<QN>9B=I_^BvZ3r3C$~9Z60tHQRNl6A8>CC&*YR`)*3C+2kcrk2P3*HBe0Sj4sPkZLDAj8LPQjdXlz4D`lp%tg{DtI7Sn=2Fj@K~MD6(PiTkthfOoBe^!Q{aaA*Z_eUXaFF_ZwJBIL(mk<gnG64^@nncMF0BPim{wtjbX**xpSw6c%l%3VmR8N2pv-cWJ67SqXU9r*=Nf&!JHcvD<`2wwq}gMBv?&Gf`U>2C=}q)#xw$KjxUs1qG4})qTxmJs~e`4fuwtzh2o{CDyr8ml*JGQ+bN#aE5+G!YMVxyhDXIlRIHsYH)_S&rD$0Q%e9Ey4Hz#V`U!#R;<;e2l+WzylS-@^p4E%tIDj@J3_oK%iRCv1Sj}u=&K0%-q&N^IGJcoiiTxnZ^*+96q<8{D6@gmucAtFxq>>5*3Q}PapN6>d(Wbzw(V&n;6%r?Yt@T&I1>SHyk9DtNDZJI~tTj2=N^#-zTrnTLHGE1ix`o##PLA5llMVe~8XKEMvilRz9f4I_Rc{<zuym$Jzc*N*2)9vAy&iMF<Yoq*t(NBJ%d=&;_<J$1+IqW?hpe+(%J5$|cwZGZrg)yUfQwoBRe34x_6$wVy#8WE7Gf%6jqgQ&fM9Y9^GBW>pmjD0d~NF)Hbkd{XGo(~4zWV9QLY2@a&<A1iyX~WOT<2-{?T+QsxApcgkIEk8{86y6m()dNs2h%N(W@LytZ%%9L;zXVQzcdAQ)Ue+v(8WcN+J(@jZCJ>f}umW+G57#!v@s5l>J>skM?R(n(l~ik(!JX(dx?d7ZQ^{>M^BdUxzx18LE(tX4k?xn|W>G=XkO-YE3`dc}r{w+As~-eYk>1C3U!p5V=dK%G6P=HI#k-pNqq`hC1T)=1dCGZ4^QU+kD0fW!{{2V6ohiZUhWyt+t>W+9~Fyx4O>SaryJGz%2BCpuMHs@56-)&S(2##u1dyJV<|c5DbA-=M&6Yuh1Gk|ZiVuweaTVnb*c$AFt)FhJERMm<bSPj_8#jC0F^=RvMR=?RNUqQj>>QV4cfv>}G>#!jjeVa~MD8Ja5A$;?Iq%Ln=PfXv<2ii36%+u3Lt*t#P`;m>cj9{xp1aF(`_+13h4@7`r+d&v#7<>-#q*IM_kph8@ijni-^O&M6Uju*yG{%m-B?0C#zHtsh6yfGu~cBOb9(bKe5Ka-F4ZbE8MP-fk^AA#t(wF#DxYA{#{1m7=iL*y|sl8pAQUx%34Vg|$kYu$c=*28~#3TY%izZpL)H(QD7FzO_>W|R!A!n074_U8MPvUPiN_u+#c6O09$7J}C8%M{|}mhQ8JVws&`1cl#jG`H>|k_mQHD_1}<R)FIiRH?}MlqSxAG6WivqCdR*bW1dGnIc9h6+m<Q=I*~dMRmxvyPz*2CBKY1A?EXjia54?6E~dH|8Z@}e+3GP(`6CQ=LlUoX6cumoVc*taooPKI%%LV24idej)t%UF*&sL`gM$G*V_IUr6r|VHqC*O)yy(j0R91j3awc=G>Q$uwJbHvB<8ZVwRJ9&j9Vh~({vaH%K8+|r)>NA71`SA(G}AMySs5NP3V`>JmN1-8@M58;6hs&(I_)=$~^(ecBm8C7*lIrC%_uV*k>OZ3ROFtYi9`kW%ISn?!%pzSDmuHU4zYs^ZvyY)l5BGkZ@6JdF+mbE5tF~tfl>O-E7uI-WVP`$s7~tf<*54SJ^%f8-FmI$oi9sU0qJI<l;IZKJln%oNL6Z>b#G3_a}=6B+yw9H92-_gYM+?mc@otawL}?Et%0%h-pR*uBBt8#h^Kao{wVvT!8{9q;2x!c;Q%XH$d7xdjO;u<Dmy)17WEL|4dQK(&D+mmSnj7h*5P?-NW_MwMXh2U&diGw_f+w1b((C)M9n9Qk@0<&)Wa4LO(q``BNDhq;O(P2)mfIz=|sYPxyIrV@LXqF2PjXrsW0XzJFO4%zCjN72u10N!m$Y#|x`u45QIC4PtY&%c>Ed*F%GF(|OFzrA@wv<QyHH<{tC|&QVR4x-V$;Oz+6Vk~$P)4Q2+zvv~l*A`oUgW<YbLr3RUxi%A@Tzol9_t;TU`VsdKqluRK2lfSZ>p^k`p#aaU}qYPSX1zlq2uX@2r+}<Y6Flea38rEzzi5@x$Q3>Z40@b<UZQ?VJ1wvyI#)|JiT<p7y*K9a1TBylV5i%Xv6Q!01te*F`ATD`EC~!#4YEQ%0nV5tivO7BGM`{I1ud0iRT=VM>!&%+g4xB+ZhQ3aKdo@?Vd1G(=R`bI(za2OBY<L?5T1v&lAtnX0(-7=iRS}U29H=3|eTm&M1V;*l{%nMCh46PMNHt`a7u$KLhOyS+E5_T$UJc2=ZS+n=aE4ecuL7Etfv@@yI!Z}g3CoLT2Lkn~fT7$X97hDvEz^QS86qu0RLe)*HM(BoXil&m7a(!VbPbOy@-ldm!LWBa1&vcK8u5dAC6Ffm7KNtsgEJnaG<`YZfrQcsR+%7R!I{i-KG$c!EEOBzgyoPa{n|6nuGUqS46J!1O7#>M>te0gGDDC7aV{n%M{Bie&5?rz=cgawEmCy}lAj7-pzRZ4YH4w{3byP+spZCe_saqc3MzJ1tU|@%X_2z^%q=f0(MEzC4&}LGqf{Tlp$dLxxmFYBc1VUEW#OGv$lD?MLw*HdiOMDdoKz>?o=V<Fb^xfMK=>!o7WE#6R)?#bVtuw;9y(DJ=qgrkNt{gU-qq%VCo|Cs%uk%oGSNmqMr`qo_2*L|9!e@bASveVlkK#;C|dDn3GEnD@pk@TM~Rn?;LfTZ(#~;hcFBK9R(Lh?+v?Cv28{gbJuq`UrHkcyqwa56AGLWKKD<{slznVj{?UV{eJuFsxir-Yc#P1AO3NdajgWBS_ZXHXJhkd$%kDUCFuSi;N~I<A60_dPr8okMH^@0$*+|gX#8o#2cNgQi|KKy+ZI$EjakyV`n(L)SCq^IjlgPQmsyZP_C(-&K--CoZ#E8W~2K>$C-G|@ffNx*l$FNMJJ+q({OK1L;KU-b`yqBg<8bFJs3;Z(WfFTAgD5jJr_*-Hv<MM1KpYD{99`QRSSEPZ5WXO#<qa2I9Hn&su)RQxMx^?FPSZlq%or$}s+Q(ItboZnSs9t{k6gIPQ;|<P8quS8)dv{RborI&xTP8FfnL|#ti*{SrDjMF%1RK}xwytePG$ELF*Vs%udL%NL4ycd0*sgV-Jd6hFK5b>_h9kw3@)zhGF^>>JL*JrdfvX!vHTs-9jDgq>Mv5k#%-{GrnGVQ?(zqG*RLC4FsF&u|eMvr)6@_x`JlqB=Jkp{!|KA%dhPyJ8gNwp#Swgv*>q%sacc!Jkdl^(7)?|YIefOJtQt6I5V!@@`Cb(WFpH11WJ_l5~+mmi7-+dX<zP^T!e+L7ffJwVM;0_Fc*n%^Yo;VwJ{)vrFZ#sv{1#T&{uURo$7wH`irq_YtT?HoS*{n^32bc`LP1qY1Vx$eRJ|rc7%IZ)mYr@TBqgQ%+bMfkZQ_#INFcBf7UspH=O~_&<{#rmc_aAyIF!X=wwSb}(4nnq(@$>o?lN^y`Pz*_%w*LiiZS(7Y#>`X?zi)lcLjaH~GN!HnfGj$;H}-CAxW;nx((yPvZ_vXOe~`i)j-Xiv?+?^yc{YDyk26bt(?Dnqc>~1q1R4m%HiAzKGou2_2niAy8OL=IU<s~B5oy;mP@gSy4%D}Fp;B<@bSe1Zl+s5`6zVKEl<%f^rc~E%mXf3Nyc{bO@y=L3Aw$J1n~bPn3*)c!2`*8g)qni3`KRl7B-;9tKjpH0sp+wkCnjdp?xHoz14^~`5qF7mc0k~g#xCFiOE5G+Q1%SS;0(HvG*dj;!L48=Na`|-b;i5kfFH6L@%uaiwXIUCO*2T+hcq)S8Gll0?R(G0@7MNwwf#PQrajtrfBJjVe!xoF2-%l!o-_N{-^25I6QippIA>bztj1`5+U#l0#<Bg(D3aXEDsI1dVO37rzt0^!{vO8Qdp`O}kF=Q+V*4kp4<XRgwh*JDv_SYrRc0q`F?A#&8zb>Wyc4x{A8n)hY<nH!7ykB1=2^Q0ccvyZ@iGK#mKl-jY1_XKyrN8gnC;8WKkrDBZ<(SRY{S1?i&j)N6?IWXuk&(Tnbo|^WF!46jyU<FzFosCH&{tulTz25D@56VaVDh>2k#LHz%)JQw}{i=EJBYZ-jE5Qv*5LxnF01Ir&~~=Ln8_Z1x<}iU?f5aAwKywUP}iq6J_(V`ixexAQWp~Qc1DbU}eOi5rZw5tE#zDEwC(dM+wPm>(4qr*wszsKi<C^QGy{z@AH?|A9j9tEM$H9E9BwzTjKBg5B5I4jyc5fH$eEqC(*xs^n1DO@GC8^zas5+50;*-62D@CgrCR%!thN=EDGZmm|ES{ut}8ao}nmo(I!jNb(>4HbW&kJstkBm!t`$EaPi%@a6K#EB;N<=>9M+&jTRt_FAe=nt-8FF#_zmP7VZjdL?yZ_cf$q9_)wrdQBT``;e@tmBCXWGfu73H?xNh;QgIG<GX^<>o1Ux_K>qY{{Za_VT)B8=v087GXGMp=NB{%i`IwW(#ba9)ksq2&d~lo6wIZX7#rD=8wXQu-+nGFe)h6f$&X~efN_44WR(`XFrqPHMP2ytXo5vXGZW))W07%G~r&2IIQ5{1qNM2r)z+kZ3;F?L7kTzGYfl0r_WO&A!BpKxALOgzoIcr6QYv?gLH7w+}o{N?G#c1+usnp0td!OBHetZ)hP_Nx>ZHeZ-*lFE)AfxH+K6=plV%v_RXGQSTttpIw2OJe`_)W}U1g_O$3>5lSCiJ9d&;+J^-ieuGz~aU~8-#t!tM2=o6yFo$`UxTF+ILu^c@4ihUGg$aD=Z`pQ~;T3@mM~qlFW(b<+Ifauow{YPggO7B&$f(bEXE|&MaNJSW(5_sn*V&u2#?aC3@<OOW<233!bPh3V_2EDSKw4x4>Aews@jksbr&Lh{ChcWO=R>00nV9>#(>zOM(-^n-vB3n7(F7s-jB2CBDB|teq(@%5;)2I|5@YECCIbv(=-&ELJb1Gh!gMdH9)5z3}b}3opzSUU=h$H(!`cWwZc%06%o*$&HnjU8m2gNiNOTT@%un3CPlx1-T_e=P?3^YL6%RG{YG3L-EF3!>rwHe*NK$9dc9pbB85->IAb0*Y?+Fw~Qv(%^RC4A*N%AEl|Vz+W`w~QnbV2`yGT+Q0CaK34CV`1EB%#ZLA3d!jgfu*1yLN2<-I<#Gkp|`r@xDTIUzrd+T4RD>r7yj~E>WM~*A4dyq<yp?qcg9_T+&IFGj2T08GG(R@!6rxt&ReRm4sjv0~^)VssP^D?BrB}8h$i&1=dzFcc87b^v6Qnhj}AD!1u+i++MspWAwFmc?^#!gMWJv>ek(MKnVi!tT*1x_B(AV_WTr0l+!(5-j_fL6l-X$pB-s4iA6ks6kSW8xhmnOWR|Ijz!v5+4GF0fOxTZ`u`LN`wSW&r>s?lY<B1ZE8kd5zJRn`qwOsoQG-!z{r{g6xLK=G~7f``gdWWxD?x|_8?AQ!i*40rCPZ<XXydb1W~+&XqWVZilt^UUT3X4O}|Bsxol97vsud8^3H7U<EO1JZ-9g*SppS6<+l%-U;GnIBwp;&M9xEu0h-NKBSi%TC@LnS!dN}7o9?QW_O#4tQC+a5856e0(!gGvRt07<G3IW8ZcmGUc=_oofQ^y#^HKK!Kk6Ft(Prx(DeT1N7p<);0%u=teR(^tqI(FgMTkuFoupR4i7NC5GIBsB`h<ujLnte6=^McOVAy8Fh=<YLx#guwc~+2hxwW~t4Cgd+pj9@9F0cwHzKFjzg_Sje<{aL=74G>V`&=Se2?nJiU0R$fjFmB8m4cZ#Whj*~U9&uqrjR@`S)K*bnyhJNN}PomK+Gz?E1kd$#67)~nNfBE1Xc1!vJm0~4VsyYqFM48!6Ri=QG%A0{jIai)>hXPX16bw;qp{g%m_qqY<yzmr%D4+n4B7(8XLi(hnvi~PVT|ZhXV@2M^05fI^#=+a_aJ;S^u4y%DnE8Uj|k*4;>A`238&PpKSPnV)7NnG{hMVmtD=Mup3CbNZnFjE>mQRA-duZPR(Iq7fbiGz0plvA7F4t6#8si@WHZHqmKkZTcjdk^R|j_lZ*cCqnlAq0L{uLefXr0vPdiG(3c6Hk5V>ZiegPLQlNkY`4;6ny!1tG5K|zNpqN!rAJ(xHQX}j=NR*-Go@ov-1)nm80h&xK5ulDl1ZY$)63ZOOOP~V}0mnO_UR|!u!rjH+3`Hq5J#4yD0ooV3=*I(yBlJ8EY;23uvADe8l%+%Jl%?b_pc1u;!mS4BLqSL^FZs4A)EjntY?@^c;Wz=X4u=Ra>V_h8jzIVsO7NjUXUy8U{gI2S_~3+1f?@mo4z;VHP@~fB9TGl(Q-uQL-8CMl5oIckGB6K3?UuacInpv*RRFEzrLrYW2*ob=Ox-oYhd_=_zF#Ceg4Yd52jV|s$u7DcJ6Itb$+uzQ#^!cWC5HO1tt-fFUA>Q77-7uaCwRU7^@pHGYd+Wk*;(K&V8Fx-?>-T%+gCS1vIS)s=_REr7hT=&Zr^BqyJ2~{N>Zwrn?>qD;f=B5kXDN_S&fX2k55{Znnq?1h$ajfVFN9RiFT?^6VRDyyN>!fGo#FPt*MID!gZ>5a~BFn;SVf~Cw<Yz<qIpg@<UuGw7C?`h{lOf@FCwI)xBv6cE&{!h#KnUMIqcT&X&Me1dNA5M$kdzBypvv7KalRwgb#p7C59*ojq5m6i=5bX?UDb7*V`KGk(e@3$N&XhaJ&KO8f^e)Z;Oi#Sm($H$4-FJ_%;PX~&&gbktsfUazKCy0X%U)Pj;(&7{<BlsASdY~Xjuwa6d|;$XJ!+(>s(nXah0fjZ(Y8_#u7V7_~oTc2-}Zkmg`GA;>dy#Kn^`h3UQzw?M&h^{Ms**Ub5@XTLiA_4rEt<<>(jtNB@I@nMFCYge$?&oX+eQ^)Af##iU>pInhWU&?S!Ax5F6$BxXd3jC|)qpVAM$m(uM_>bz)^nzs!UN76#OVM`RUK13wX!tbB{}!58L=tFPq`h%&x~=ttyWO3jlr%S?r2vKwv9Chq9>w>)uWVcK*o!%=s8T&wOLB#*0ZxE92QsMSr#<k-w|9m^6y_ha0<~ierw|+c{@YbJ{T5A-3A4&e4eq7))hCP)ufwmUV~!Bp@^raZH4;@dz;+c4*yztc7P{ffwWWp_2;T>L1cAFnhjY)!0icJAF>?8iXf^qv_NT3Lk`l3(h5`!cR3g}8+IJLj5(wFDbf!l&+Mul?Hk62kByEK4GDB-+Qy6qObFRg);?daAdbtK)$Wy9CmOq&1|nTVL^WS;Ye`ub&Up4=v;2vz39x=)1F@Y1`3OsdjlK(_mxbAE)L}2NSVCWD!WtK$FR5(G^3TwdndR1P=krlxd8txLFBF$Rddf!Ud+JLS2rSzzWH>hk5e-&0aMW%<PXzgYSc(CAiGtgI+TSQzatf`z9_uRPP>|hPO$9luq!3B_?u<P!o*v0Nr^bp0jO(=k`X5426E(9)8{L6WCp32S#(A*iBYKNOU69vq_<>6)end7UHk&4Mz&U>2j?jfx5>gfa@iyezSlb5U5eP61-YF(T9bR%8-vR`Nb~pt_OPG0%eyj-(=UvhHDed&(`e9LQBDFxH_dfi%_1n99zkLF3JA1b_4g)?W{wvn%B`F)smMRsx=d($M&MIKolwb&P7R;nky4a8^B$fa{!gHh`C>sU{Z&;qfvcO)&O9iBAexM4l+9Eo5v7zwXQMad9XbAtr$!n=J8nk0cjI9D?#a6F_ziv8}3HkWSjV&Qh=dsRw88C{dF%xWxZFyDCt_C5q^4+=k+SY``;!~WT)Qarl>Ms^oWUIu5sxBbkDGPZpI`M-F_6A1e-IJ$&v3T?si;}`v)tK=gZA@b+NT?{SzOY4TvoCNf0$P<d{S8r<I~6yg+B$;BMmcYD;C%yB!3)Yh+#rIQstp5o-W|>i;7Y8Kn}Ib^wO3OIo@+gX{ZIHaBPwQ=M)qilhG%3sLiY(wy@@v$Qp+jLRS!j|I9py62nS+;5249b8f~?PQt%=LM!c13Z79`?A36PG)*yIk%p1mxw?K1WDZ>@w{FxD|c%l#fCo78Cg-fHk&Z>^Q4F6M%h7N`fmrTx;VUpG?Xc2&0lNlf=?!s=w;g_s;YF{xR8K<A>%2EqohD&yO6dps8F@tOi+rb)3#WK?74h<~YC>`6|QDA!TS_!USm7lik4H(*`FGyQJi1H_X%Ro~C!_>-Pe2ZkSAf%**WxZ^h?JYO(o{6mWAl;VOi^~g;l)Iq~5#fUdI;z1Q*(vIVX`C5Q)qCji`Euz(4}>mxy;hzZFE8RnG=>TB%Zh1QC^mYe@F_OvJLNfy<iheBU#O#fAxHwtOFh*ZL<+|=;vh3r#Ez@a7MDt?nDR^FU2PJQqz=KGw}#&uJvBM@-$x6>12Hw`%Z;h3?nhFgH!y5e#PgWzkuBB4gx4BkS+Lq<sqyyGTQ#cp7P%i;!2lHa1u~t)Q>+asZ30^<%{PX6d-?{mQ4KmEzc;E&;#<G?cDmYVR2S%nRg*A`c##vO=Bw3)`Vruap+jJ!SAaO>5GLuYnEGD{dRDBAl)z*a{f}`BypG&Vb7JEz)}h{XYB)91bHQI%I3h~lrv0+}vVy=JL6T=92G=V)*p#=M)3SjK>%k!7?gUAq@_5F@&pb8{UBVMQcM+`??1U#y$Bf8K4CYz2E9^mNgNY+izpjB<M<LxV==H4awotq%4cBtv`FPI3H5g1EFoDxsi5y&`3rI(*8if&~d;E*m5F9k!K(hpFK}d1%Q^;_B8RY2cupw`+Tk=>NQ@lqhPw`P)q4_F0)Pk9F8d3xf<z9llUYQF79%0pr72}Mnjib|MHxH%YKnV(Y9?t75Jeb7|o{9x2CigT@YQ$cEhW_uAyE*Zm!t6{v3o|`>fAsf07dV}AQOp7zVY|W<LsFe08~vkX>m{hk5r>@Gk}@4Qma)z35((6|&Vi4!qNbn7$M`aWwWQ%BytJUit}wnQrW{-NnDy3W_rEk|IBaeD2A}ihj!tkv9yMv{6@wY%X%EjQtuR~eBNlA0JgK9cRS2CZyKoP`l0f*Yv|oG$C#%%KqVUq4Ee)&DZh^v!<eVI5b<_%h-4<*~G>9>{JvsVCXkLTcS{3eS2=IXmc<hoi*3;~;!(Yb7+2Do-%EN{w{gM`2;4Sm{b#QF`IYv;CcO|w5e{dwhY{S8la$8uUMskhQ>OzG)Pr^z9^+BG-2u+H!VNVjP1MkCYOAe^h>R{JjT@;v~!%z?3UZQNN`oZz)g+(WUs{09Vp0Hf4K0elzoIH~7OWBBTC5Q0RhH8+a$sm?Mp%NyEuy9Y9Pw~(noJi;++NfD(`reQh#4L(8L#$s}<Y>%8(GP$67SKttGL*|I{%1)3waW%hG7>j9$rLw|dK#YW=gE=z3ZxPFIR^B<a}`e$IEh?lFIyjdjPak=qSodXq>V^8QV?9toD=7uv|02phmyEsIr}2Hl>h^ijV{!RpiI8lh|jr>6B^&aq)0#eJLk`E#t(SD6L9!G=ll@o+c~?a5&-7=RXm7_U5~m$t_YGaqLYEvm7srKx;!_;c}7bX>4w<lcC)VJp--hLCVD1&llQBFU_~;PsO-yK^4K~N7?ns_6g@`1WH^^!aloyvSY2bcHd3*8;m{1AKe!sT{&;=w%7f;&;2H5d@#{wG&W+}uuA}$F`u9>jco@x9mm7r(r^TR^JEzpG({mM#R{ko=;1kc$tQF8kT-24XEnQ5CyhO+~M2als`LJ2JSw{s_Nas0>BqG5`btz`vfb^;mpKAT9R7|}#A{kS2zLe8y&JdW6^p-D;o){So1L>zRB>2T_VA}iJPo-ZB=9K#8k+j-EB4FkD!A5L)-RYDyzr9SemKJNW_Ys63TN90Do^=vm8R-@C_>7Zy;>5^L4nBz;Iu~uUKI7i8(zR13EtYwREmu!LVb{>(eW&?Pq_&rHt8;^KRX)1A-n%NjIF<RHxr3F4d&=dXl>6ieKv|S;z|ySmwAP<SEaICtDGI}K`x5V6N=72jqD?*gq3MEeQZR?`NuU2i>ngn^8O&7{3lRmC#X*-3SNG*~!J`uZjaj<UPwiGjKbdC{Js_2K3@mbf5oKWrbg2VkrIIL(`2iJIPB1f$*NZc1#j)vKIOtqubt+_X8Kun$7#I;Bc>?rIwozO5^|dX2jB7dD7aw88`+M6KKfXWcqx&m<f_G-nF1}EzoguYXJq`5wM9!T%yF`EfM88vla7zr!WphliS~%UBqZsICYJq`4O)+t=$5Bike8YgpD(Xm)fMi^Dq_M4K`vkI2#-a}vh>&Tm(-@>1{FM;7igZbmI@Xu63v_g&;v6KbIh|t%sgpyLr2Em`X{X%pGyNeYj8^IcYb)o}$;y=g+`IzCOpeqtJr<+M8h=SQ4je6;3nr;LZUIbS44|F%isQ~D0cK<%wnybsfqb#p1s{n~^|T3&Qy}+uCzl=DyGPx?FN}ZH;a|W!eQgWrAaOpsj|9KFCZ3^_#oC{wDJ@S61aej9_tx-PD9x48&x_Zghe@?aB|zFY`6F-xB45(N+qXBTFDdu_ReNOv7fTA@5l<;g=8|NPVa>fVt_BGT6Ii5DVLvqT3|<t=oleh@E)tEGQmsGUMDmY8UQ?0<klexUldCBVnt)}=tkZTUwui}0y~R`e28cN?=~Q@Xe*F;#=O~vnM>tPHf(Kbq>;+$`Es=2WrI6pjJ%lz1L=BXk1&4dG0t!|mF+Z-R8l9={^Dgtoq(A7}&qhUU1WTx~#T1Fx>&es|1==2FCDD>u_RL>#^;xQw&L>udZ5dx3c4Kn&BT3a^?pXKHhME2Tn<3r5c=cBMscqki8b*98ZI(whV>W`^<sCx|>0#7m0WG1rXYNcJhMF+=kJ5qRf9VQe{L}g^`s0Dfv^n{GNhd#ew}M!OF;aapHhw!&MFdt6ETgb6Hikh4%%NL`2b1;UxG)7am>rA=i8kMbTtaZIF$4KyIQ!9Ug&pq5IZ!)P1WlD4w*<#OFzn?PHVl-*m}X9hD3WVCI&F!_*(YbxYAOo@dzHXwsv-wrHD%qyW;RuqIupwF&2Gkn=PwV+aw-7-DVWaA4zb?4)-ir|{i+}8Fz-Y+v?CQ-fe8<z4<v#~B{m=jJ>O2SZ!%}e8y_Il<k)3m!j8m+97!opRd^M4-3vwDR<1^2X%mahFjGN%)$X#81;W!#8-5rmLSwvM=W%s>WBgc8O64Z*s`Wjm0BLEYr_p#i$_<)eC#iuG`C$R11Dld9w6$T}$9$TV_uZkM6o)M4{m`91@_A9@Z67B_;ST4mbn*$jx3_wLqPu%sb?QIoF7JdjP&RYQ^C`}C(K-q7UI@>=`(6IalyG){|KdkH1ms7L1}|2u2;A!1V#i~A*{^mm*AJzgC)GO?*!}C1)_0pat<=|FHNUuhC?up-H9-)iZM>QbqzD)_!E?4nZ^*poRqMFx78j%$5VqpN_z_|T$uz1mT!WoFsDpSy9S8oYdc`o1Pkihi+f^2-OIxWoM@Of|PQG3knK(W=>2u40rO*<<G(MDme2p4Kw(w<LHYZq=;{9->z!K16IEm;rSCz28FmefdfO#LryQ=Ega$N$CLE^No%xc7*5@M4tLMDIAWmIn~nn8%&XE=|*?5aIwdHtR{uMxfUmp^wNB60d*<8&(-Na~aG1ue_ggf>t?I`*ahR^2?=sw}~?0n}AO2AE6EP9=vO&tx3OZsfF}Vm6{9Y{sp7spH@2nk*BPTDeGjqSQ?|b$4OyQ0oHgGnfX)grnX`c{!Ha?(SS}ZrzvHka>1P2fO|Z<rg{=8eYb^os(CYpry<^%M~o>1`wm5J`h09ESyu3ZsBDdV}b&s+rEz(Y3^Kwj5J7y_3Wa0&req4Lu-9-rM33No&W`f^?%i<DHPfb+f}fE6?jkOYGfFFU^dx?*vfKQXMwVOnzL=DlF{z?nahSJA}cv5K3IJ@#k*~&jJkz3JJP<W;UK2*ruQtlS)DbtB+wacih{w2IsurH(b#p|L0ocnX@;d;UB<A~Ww_U1h)$nHGtthH;zXamN7knGq#6)C_*Ho+of<wia(wgzWNFR4oQ?2bZ#Ehj%tn3UZ~x#-CNLYmT0%TAN(cOVNG#X+zL!;=jortat?zDO@JF$gFzyP(^pS~^N#;nm&z^E9!QD`yvRo-CQ+xPs8`_^39vK@Sn|il!>h1B-Nt?_-Y2rB+iWezSlbxhVzb~GziZ#uIiIBDvU5814Sd$P!^4?`k48JMo3k_xXe07usB4XZq5d@s+sV|>S*Se;E@r$D`{<r)urhhRrgVY=ISu^m373lnQ7gU6R2AS!6e{P0vp`}s`It#n(iSp+38Dka6Gf2F04KhmH+I{kyA0EpTITCYO+kuMEV{cn9P?UTd5g!^%xrQ+82rrea^V{he-rqSM?K{zX{1wKU;?6^fzl1T&62p1w3YdUghddMIRSqJ1bP0Ka7`B`*&Xz0X#w9^{8<6e`i>9F+m1(8Z2yKDBO{Y~VA`=NqK9CkdJoS*?vF!sfOCV*-5mt^WQLc{dJ?UL!NVK-ScH1<yr7RIzS*?!>XyTKK+g2W;5w^}43`vSoVw);l#bvW;gWqNp(kgH};9xBosf%YBf_e})q*7dJzx&$WbjZOf`A}wJ4$K3txO3A%Y^}{><5Wm+d|qPfJGgjxQF&7GzGbA>f&m{B0dd()eH^>h@J<F=du=G{i*YZ|`$>h}E5$`Aj9r>(4J2^JD&>VT4A-GxRv8;-dkrTzr_0P?fr!=IqECjvvh>i_)F;+A>k%l1d_9d((PZ4t_$W}mwR2T)CUz}HPk;+1-;$h=inTYaFE1<<YnM2$t_(J1Y*wPPhE^%crcF1S*X}oe_o4roC|mQpwbmwb<D_N-t6~nwNnW6@{{!xrPG7UpD=wF!oYr7Bu)8X}g!U<6yffyHU|`7^V>MWFQO*w$8!$sPHo3|OX4x4$7Lez}C2r<?SykjYRF&LgNmdc6suijqK4c68J4Ocz6U88MN;mtNn}Gz9*q^LwQ2vg(^@AX;FdaN9D?pSS{35eyicPg~HDw;ZrXs=Ukqz+*DN4ZJ+PLdPsBO3NXsG^%gAdznzTrds77JC&^=EuH%HE#d7c3)eQ7ul|V`B+RU9Z0}_IE!WfAb_rUqbK#*=s<^UQ+%7IZQn2r*HVLPyU1N12dl01dgE-(ahQQnwJgV2<vgg-3r6!N4gpInsAL*+IwuZ_slxvK%#rs?>E<O>|NWA(1`K&A-d>5L_8;lpe3F!6_f2*bl0e73<H7<|Cy?Hr3RnW00~>@V{z>+P>(_HNzQvBZ8-;bw>PEtg{vA<elA;=4O#2|;qd^tL2R$XuYn&PtES9D$n<sh6X}it$yUWL2HGGKNt$R@oH5A@%dbBKi0_gr3$JXxMZu4tVsfCZE8sdqnHJp<s2I&orU@l{ez6U2DYcm$h?o`n(^FI^eX}Ohn&ES+nHSCCxHI_28_hc#-o_&jk4K_$@G6m@DJCB;<iO&C(Blt`gAyIuC1e^P)24ar&X_79C$_b9LwTJ%*=~OGgq@zRzd|o12zVvKGdKUd<pO*c)5*c5GxA~#oaxM?2fN#AY3R`Ut=;Y4M+<T?GM=*bo1MLlCy<^k_rv3#sGTQSsBbSfukA#l2uud?W4QB4(W!#O2UpM(l0d%x3NJOq%*oK)^t`pXwYRbEw)js^nvn9-huTkvLLV=4RQrw3Q}7(&FgCr(?EU+kySy@a3Gs~bpej3UvsN^pE;!MNy_-*EdOz@{66=I&m77oZ*0&;rbmwa8v#ZUIH~2=_UdM!;-#yW49CV**ZBo>7P;c$D?yX6)0-UOc*F}BEnyt*3ts{wQ+O!(FsI_@N6GRz^Lv7nWc*4vX;l3Z!bIs93bGmeK$qkF&s0B<x<<&Xl=%@*)U@mPX`9dg;Xj-~BTUu&FqxeVA^1$6<s3E5@gzOb+51WDMwTC}nEY}3DQ!g~if?ZJ2D(OxM)ps_q;^M4e0R#$mNf!x_8XA>zgvt7BwWc#-swocxQeC)!HlmO*9qJY&-&n2HQ+UV8ueoG&vffNaaJ9MKUaM&-qEokG*E7}a+}Rapp{@4A#mSSUMbAzQkDWR>IyqUG8iPyn;gP9{Q<F|8;?jBY0a#v0=O|h~@MEe)&|%?hy{4x8#c1A!Ap1O>S^(rA4kR3v1&KQ0dmsNXpnuFvF9_Kg+ZP;Zh6Posl`7@ZybJ~nmy6+1%VNraMnK1#eJds-mRO>2p-DiNO0`)^Lw#y=d~EbY;n?uxXyL8VQzN4%ryRrM2D?*C+%?dp=^1%vY+V#PyBQtZ=c*SLW4ozptGBua-+%sfyCm|L3PzOk_8hFdk9=^X@C^p5TO)x{0u3m>)D)>As7BF@hOMHo1yz-=Mh;N!NWZgQM}zIFj(0YhLR46&+Y{-k<Q)B;I&c4;z11k_bP?^O+V@$A-)-<kb$(u)83&G|1*lXnK%{6OFKxFcE1L|IRAxyBlS<H_p<p7o;@mHn>oSl_0!&t{L%_4uh12Cl-PLq2sv_bSYpw(fgEc(7L?MpbRTD(CvOHG;-BMU&<sVdfghA?_$B#624$oGX6R3?_FmVDeluG9+mkPDgd&^~tofrn{lxw#m3m0M`!CUATT0de@oB-@*Umje4a{1`xUI8^94fggr7;_QSGL;1IvOo;*UI|@;ci}@lyx4_oH=O%LE;HQ+lI;otp6;7j1rCBe$>Eb;_M{h5tH7Rg=lNCbmm0fo=H*SMY*dZhYF9txP3wo)x*OP~UI2WUa7HfqN5kcj=-x`R0Rf#HZE87_^ER)ZriclxJ2&LbbtWH?AjqVP6~i2?zL1Sv$xewVHuGGekm>;j+3t{%{sZm4(rdMr8x%iff;nXXA_U*{4<U9(u5a)K$u2d&6<zxFCWh=l(K*mF?*#j{W`V9!<N3&z$hFjFVpEt-bA6@SPMx<C)CquHMY2l3-e#auO<-z*7b{Yej62j-7yIQ|_x+biGz*iD1Tmuz$6c~eH>`v07kJTO^86AmbLE$C8Ja)|O|Vg@NgPQ+DT|)Ql<~N$7dxsJ!;4=ceo4JFjQ+cd$3HndKJ~8V^$C2&-YB`AK!Y8KkCzIw#U&u=C3K|lcSNS`Byf2+uz|wuF4d}y(kw8GrMWX?3W#^u$`-%vzSM^$3?GdVa)r~&LYP@B2;_67jLuatEube|rh_w=*cu*?eT|}%&NqrRh~u>%upKPC-3H#+hS&cPpx1?1-k1lEhz?uOi@Wcp8kd$zfmYO4UwH^Sy#2EOcpVDsF8{-O6}W=vuusxfRB9jJ%{UY-tvelL2D}ymyF+oP{u?IU1%g->FQx_8>k0DRyjq|+N-G|urd5He=LmUul5WzrKB#=Qk1gRas2x<Dhq~#1{cI)Ju`amq6?0UrH@YCcvE=F#MuHXgI|f_nVkxE#L*=NuxMgDT-@!8R_$#BsCw}6(*8I3v!9U_PFrP|xFJ5H#;wo;eYw+>E`31RZ0&;Nw6)ulA?+d)PV@n7}Nh%<r;HV7xs09&-Ug=%&sarkWfM6PRl;D@74V}?S+NlZRB1_Pk?K85BZaB;OAX<wtGAYIxnfN9nFSy~|{n~bmL9>(n0U0=ijtsWz2pW^1Ob6j0!7^n)`VjPimC8#P;378&;Vt}SM1KSDF;L~zcl8f`5A@jvY1l_?N@Glds3(3XdpX2V6a_W(TsFdWiwU4$8_ZC>B!eG`r<WU5h!-J1_0&r9(hRQHW4driCMVV%Ipmg-2MrFNcz)|9-j08;DNRuhqtSLYDAm)yj59*vz10>dp_^6EvXj{ys^Z<$Ao3ckgWC|Q&91A87qr_l%9_e1%)1ka>xqX+@bSSeFo=dT3ux~;4Ep=*UDQr}&(K%tX6R}EjCZ_Yu>#|{)b@%nplXC$kpNU(^1sydT#B6;QhFrZh3r=^qG6w@R8JQxM)_ttZ7O9{zVoRv_la%hO12z#2kK6jaTh=x3Ta_FyhEqLDf?1QzG>8o9YYaiy?gl4pHH0{cA)-9H~d)Is7Xzyrq2Nd^^o0p!gS{;d!3#KQCi~_sj;H)poZ0<Yzn$YCS!=~er+`%;Gkn2QeP5lJ(u<(L&8T7PhQC@A;vj1V0J;TV$Ck#(uV$Tl~^bh7bPx`u*DR>ctb7K;ff0k+0*Is0@Fa<O!VT5QJ<OEAP_9n+cRhZqxgX`CSx~9*n+blLmyT(f{M9JCT~l3a!}9%f&1pNH~;}rH4I;~8hCETCTK<<1{){tEFTuJVjP*+4dKQQ%}giGHplsBQ;&8h(lYj#VK~^*{SrY5Qj?A~$T;;W|LT@b<cqPGo`IklLNq@z{FcB)BY-{L86A85jVaDE=&w}_mt8(D7%m|>mST^wQ%<xnaqRC#N2bPpHd>e*86F?a1VHLkO_ge~p^Voi)N8V0!?kjt8wBSXtDP>@8`@aG0((rn(V&mvAxZ?DY|Uo1;|$1<N-^)n(}0^$JJtjGF=y=E3{u9bSc7bjqN)ON6oJ4^L?nKu9Y8$M#cXw9sk$fw^w@V}%4plWmrO$tU9^_Wh@}g&w2sa#oq9L2pcxrF*ZV@WyM3ei)s6txoenWqFGgwDwB3wXQFkwHJI?j4YIKF_^Lt$0sK@Q<7EO(~7G*4ZnJytsG5aZGe<tN$3gE07ck)OS1M6YS3ySdXd7_(Hq68KzrT7=rI5%qPa~YNjI|MNk=(gPrO8a}5-3UO8?Z)n-ZRtubTD99aBi#qwQr=3uIGv_Wh^}U=POG3Ep}xCnEJ^-5n^o;G-`VJ~_&JE!>JMnf8_fLwN8Y<Ow{cyGqTlr^+RRBcI&9G-<ySzrPtg(`tD;ygQJ##A;G!TBq;Ls>96a<ej1*<lzH}rXOR;284ymC|WJ}H{6I!Mvs*XITO7l;AzY$=~U%2bFU)>FmiamF3)m7O9(7oS#?X}l?StjHifU#Tap1^i%4y8(Mu`6%cbRLjj?Rm=%;NP#e97?W@Flmu`@F?g>pJ{pnISGfv%lACqjy1fpKL}H9IBWMD`)5E_#^K(PFYI3Xt4bQ7ZMD@pQ#rJ)M;F7}SK==7Y-g*TxeV4z$ZPEGty-$`vk9yWYZHIO4ry*i47=UlZ*2dB<?YUcCA3NrQ+=2n&3O4Xx{dT{qlZ@p=JDu>ueHyK@rzhiQT4uEjy1Bc@r%C)1~+GF9S!gQ$F_OJc}_ePEkaybXlI9%WzEk0?{~gk#!MyiPaclK|If{5Y!?nJ3>R0bLBAZ9f4^=FLxR4`7BktW{3t5Uie<Tv3W$MyD`&hX54~1T#g*@<W}pU29opg+<OI7}-*U%<Hb2H$3BDv<ENK1|`R&_p;0X2IHd=1nX*FX$UI6dL@p(pL7O!P&z|XJ^xJ!zoQju9XM0sailW>}!u^+e57Y28Ca2?LO^MF(An32U!H<>&r{)B?cV^sOe8cVoL3iOc~hyxLBsyl~xI%UHgQT*w73f$@Nn*C78j3TC5G}yMc`{~C!4>txBkH)Q!@cg&%FnsZKM&|><ZSO4qSwf|B*DnR}U=DkBcV!KZ9G*Xlh9n*!)6!-4=9TU`Mq9##ht4}+ZtdK^<aOR(?R<RqX}iMMN^8qR*Tp7D3&(RL*CO29-3yxv&wO?pfg0ic_R>>#iZN3@V-zVXdQST4f94%)It4RMbNk@DP}d`tj&Y^7P%55900Vq~x=h5xgB7$hSpQCLO`N`XGW8jAs>hii_aDI}igl3}UlYf|kizyXuOd9Yt)0dcvC(JH{kFiU3N|o^&{JJ?lf<uilZ|4dSy%I~4e{?c;QGeo+VB-O;P{&-kN#%-7-H40x0HtB+E(bjHZeYV6m!VRn~gOIB8xXr=lv})Gla7JhN5$L2_-U+VBqiq<U(l6d-F^5^FvQE%)I94QK0f33%0x=?rhwV;R~S;UK6tZ{AwN6k8W3)0cQ={STe)J-o-PnU!NN*K&N_uJYbQKL}y0R%*YU62ff4q`!)Q*g+#-|&4#Ejq|0k_Y3I?U?ibsFp7h39FaP8mm;|Gr=yZ8w_k(p@{?5g_I~Z2(`lfillB4F<3R20AMBul@O66pE9z_hs-?aP9va};`$juQJvs<(W*I!hySgae@mwKsK!`McZVsB?3tIUAw(}O&jdAY}eT)e&e`N!JH7~MkGcCQ0q5WO}KYfEq*g)7CN3Ih!QzX4@V0=MeLbyX9ax^o9_@7)hBcR%<TBZNunIp?{z`zIhhwzrJpaE}YXZI(!~R(yy)S-Vl}UmsCi8#Wfn!CnPx&1#(s?tXEJ@ed`{>s-9u`Epy0v|cJr)6>mW;P;W;zq}g4wR}?w5T&;HZ<GV@yEV8>Dea-qx`6FJM|^U5uj#pKkv_f3LUq=i9dkt12B?0WwN}HrwnYK6Z(hQ9Y&v;hd}M$?D;4s_;M_em0X%*@z}zEgm=YiYWoAnv?4%G*v8r&CFj7r26c!gq3g4@kc^s3UhThpC1p<<yX*LqQ*AtECyPKa-g2YEm&$poI?9lLxtm4c7zPq#3xdY3!zS{ZQwn~A#vx&$pLn&BQg~03l@wV5(A*n~i`CnT>Y5ULBjmcGol1Dh`e7(|ra65w%F+gm)AAN_oh#!hvW-mI=#YBRCNPijMic*D*d}&VxD5s6^d^f*@OYUDOPM>`#NLyC_lyG*chQ>(c-fAsX0Qxw5;^@hV6GzAUT$(mR2sKpYf`s?UIDG~j3lu05p%uIzuKbIa##9mwyDbufjJ!ft0*|uX@<=w}0oZxC4Ob8y=|>nZ)FhDC89Hej9G1hfbb|@~SD3m{5M?V%xx@g|l8vOTQf$nz2LAKYO7@6)WQO$r+xRcB6-ii>jVentv%5)4BV0h&nriO|LbXz*NCYa;T?9pOxEl1Hj~`#|B~}%KP^ESki&#Vr?2)$SrF~R*HJRt8e+4_A=<|s=r5RQIL^e{l)&Rvk+r6_4C{@yC{}e65z$**0J#C$+S2=ACMO^sl)O2aaSWE}TN;;kIUzHahs%hrwb$7knvNdR0`DP9Dpxs>%SFV|YqD$ya;X9MJa%8x(v0vCjljnaISI~Q-BvK|oQh_ugjv6pCpfW=<AA_occ^GSP-VS%3`Oo7Y++JKNcKJ4|7JhQd-{~|)IQHu_g&udu|08HMr=i_X9(TXGO!VZ+YQ~jYlPfB+uOxHk2)b_VealRoTKY%<d%SM+0oapu0_+-i5ItSZqoatWt+Nzg9c?n|$OOzOa93e3+HwE%X`l0vXw_75MjwkMW@*bu4k^EF@+k@ua`m}3>}1qBBQZsl)-o}EG<MQ{K~L{nt~H+f9{8vkI1t4@(ZHYD=RSShT9}#=@+&68%z9~Y()RC897;rPZxm@6XA~-OTYNM$hIBO?iBg~cx$7m(fxmjR9W%d3s6AP1C~AUV4*y)-8jz2<eh&={0Cf{br^U^?*H@6!Pw$Sz(^g>_TMx;w5t=8x&{;x9>OJvCH<ReQnVIgV8=bEn(}i+pi2$#2;VRuDcpi;Km0TbTGcyA!P=Oj9jS2fyib$nE<fP8Tk)s3~h6xWwpgcOuwfrX!B{j-?aS;s)(oHe}y>DFhI-fur_qKNKU)Z^SDWf`)Ft=VyR~&!i@axA<6i$qvJbE0%AlP${hh}>KWFiT{(}Ka_d=61yGQuU8ctF9peOl=il%&{)6w@vAUi$rrxas4}N6jl04X)p)xFn9sb=w4V(EamcFU55d-Xv6#V>*@`HHYi{9H1sx$=F4i9$p{;f+SQ)A^>mr=VP9LGZq;^m|R`K5DhNW5mq?3P_3MoXpYv=GUt`g)$XVF;GBhtlP-Y9atD%Yaxe(@s`}y*o{o1cJ$m>4YUe9XeIg0DWdG57A~^)<-))vtn&5GN@{p~No;+0eoUD-sbXY@_#&`aF*Bikddh*cgY+vo%THpO(se5x-s2Y!(K)@Lt9C>zha1@x8EkGpR&i$qCSL=x*Yncy8q5=wgNY+q%7BXB)jjr>T4+ACsHP&EQ4&ESh#Ki*~Jq`H%)y_I&qdPY-`rg-D68JDo%dC;QM$S0h8_bn3476%GZA8{{QZWElP)Z^4rS*+4(+6I_58P<oXbc2x;hQ{4VSG;f;K#Bn4Z`SfE68|Z6&7N^YL*gj_{v9fAkd}7T*xXqh4GE8q6xtX31?&ZKqynYq>o9!l#c7oI{1tpA*n?MRH_SR3J7by34Gq`<0mGL6b>I72ZZ<f@wZMWw*bVHq32>J$%T<-c1DejA3NqYXtfm^ubqHI00_6)BsgN@ufxax0g(5vP8@&h&B>tm^f|X4$@aA^1c!Ot*<K;BAmJe-uBoUDPbHUo_1N*lzn%=zngoQgqVLX~@9yEnbMrD`oR1#^{)P42Sl-#Zpnu&4n7+F6zgOVv@-`sO?)Ph*TO07}5BGqsfc1i71t{-}t<EQaE-ycM$l`3MOrdQ4bUAHiI_|6vEPMYd;68(g;1%A7_!fCBb|EJWW2GL#lVOFEMHGpO9a<-k7b=F)WuGxKipr^IEv1uGG)SwdZuOMPv4o5<GI4W_GWKk)K5LrT{R3Q}#MsjE(>F`%8;1$G3OSWjjEJ<YWoRZki&K!w`;m&pLYG9oeND%ChRg<PrFyf{0B)m94*7Db;d0=TnLTlS@RWCixAV=G8GpS=3>y*W)6K<789i?FT-Z=gNhzxfp_idx@XY+VK9O3Y5XQ4h!y6;0#70I;Y;<U@Z_&}TFzTvcf2rc3(LD;=62%vXV^cNq*pX1Rk?!J)5w`kHGV*#dy9uFg+5+?vvL2A$r_06J>O#Fyo&soE1oY>uKECZGG-Meiizo+zcr8oo#5OvFG!T&yx%&QAOnYdjOG}JNL><gjvx+b=d8gBaJRX}CmJ$Plrp2c)MU>-M|5BWJC0?d?`XwCTe}(Qxt<4?~KQg+X8jc|S`Tf+eCF$rHBhqYb(@Yqb?`0i)d>bw#b^fM%0-$Mv$sC^Y^sFc(P{~!UH&o(!4e;u{*$Dk8H=Orud+Px+2nAZYtdoy#wzkk*)TWv45webgn*i<Bnw<cR`$R(=pfr>&amaI3n6J3`<+R40TUmv>AI{^DI#-;M6Gj&5bfUN-PU=c~+*){ICctW*9F-#%d8Ay?#g7cXWhK0WfUsP!k4G#R;TuCL#7-|I3(^(vYh$4xd5n_UJ1cdTQ&Q(MPt<@(=$E4UwATa2pBiQr|Bdv>t4%diYuM?zOz~6AI;VOvIcXEMgLJro;fq4K-kg~!pCj@9UPM3v_^{oNHg>Nq14J+!*P7LWZeeDi(0X<J<l)zW#($%5^o=7E|Ck*fokp29T76>k=Jny@Z@qC6)ATC7f!f1Exmcuwy-***Z%jo0_V|fk7mge~f#g3*xYY<378`|@)(Ny*CnhG}I(D*fa{O2AmKj^SC7(m*Ds`2v2}X0KTx&FOx=zwd_4I7dyrX#7E-gvkydb5bbv&ui?&lw;+Y{P3oRm+fHK@4zXtD#74=O#aA8|Ned_AOccPqX})3M0!%R@E*(Pr@|Mi{aO`!kOxuA1)LUqJy8Fw=glbxc?QPk>Ve!f|(blhBSbW4gM`y1~xPyBS;?7Nd7Q`zAmvWSXGlOxj*zjyu&x6fAhcPL>JDe|2y7{ku*EM~Y;IdzhI#{QB|Zz|c*c#6;DTjyRY}e=ciuRpolQ3LsUTD#a^@9_ANJrg=-*oA^Fko7|dJTVJ5Pw>P~V+x04;rKZYN&l!W0KErnItt5u)1v<i8B=&D0q~Q70fEaFj+mS76@jLPY0w~~39`ej?+MCQ4o~q&QjV0Kx8(lym*B-l&M8eWdZENrDt-8GwKsqXAIi>aDnNmif5JwsMCPvb#Bl$2<tD#pw9p6}YQn3u%87t*t?}45Bo8(e-{Yv*klq6q5D=uPH(S}L;e>hjIOa~9<S0n?MMpW%BQqxw{nY+H#*|?3CUOV4xcHUq0T!GEN?x(<OUqxwL_p{BN?M-jz!6h==R=yd?L2^D=>*m&N1l~+-VIC(=j}~jVi!%ec?v3TnpD*Ptq@bosGs}7{wWe*scFC&5B^MApbR%NK49qT$xRvCyQF}wW0$fC9f<Ip|i?>H#;)c?%yEtc#jvq<_@#W(^`!ro@N2F(!WQN&#$t8<Y*Ekcu_cUx|?XvjVx4>oS+aeo*o>3-gCd&qVX%p#nqZ`QAQzZcb3kGnFk=f6RqNa1%$R;>p9&qm>Xcf6G^YY5JFg^@7=&oK01~c-p+Q@ra#*p>)78<nr2n*Uf-)s$e5`T+C$5ztc#PQ$}N(2H0=m!q`4EW@~{~uI;X~>%|ma9Lup&vVvlqP@XjSeX^#&8R(yZ${u5y}ABAXBIU%_jWxqc|`yFhIzU{bdfq5e25AK6QFwp@IoOXUelpQo2_|a^k9=E@H6oQgyamMJLL|X2Yu#&zEXL(9i+GY`Alk@+q%8j~qTSwWs;T)WYI<^%TFuC0;5m;x~Rj4RC{0q$;C-!#!~XzN6*+0eSa-))%Vk`$AoPtLgXk)6GV?qJ9DQvj{wPiThcAn|Ja2xr*xNw+pqoQws}oz{xBWrweE0r(1Za-Z)=DzcQ|aEPZG*?4hwWj8(*e=z17A)(P@;;J}gbw<m$P@VkGyx_jd)YUcj(_0IN+e_--0GM_5EJ~4h|;sln-`HZ6c&}ViLztG8qFYv0naT&hAfrY;|X5;dJ%|`GA$=FBqvr+wQR6jeUpB>WAp3~2s^YaIeOuRM@L_Q3PGd(w}Q>P2X8JJP@oB|+9Y!hL6?(?N$EmC_pR9!fm35M_)+Pxs#0JTP0++tILQOh6kvoD4IDE&PIf7_uZqU<umRA!jU47a%@&gY5+U}gR6i?BjB;PVBT#mXvu;=18;T<z?OQmu%FD&+>;R8fnmylf6zpru<`eV#vF@biY8RGjd00Ss@kRG2TGQ`13U0tP(dP%N0g=A{sLs;R{$k3U07h!He`pD7jV<x`x`x?X~_2V*}p4A0B8dP6^XK|(*z0}oWL&eo$`%b!}9F8Nvi9T*ygmG!fSLLbmEJj1DnJ}-rz9SvExmGxN{>9_Nth&bkpi%|=PU!0nQ?WtfCXgCVRT9rEySMRCQ<;wIFpnw8ezDK?&q+y3oRTie^IPA13uC4}*4of4I-hp!HuHD+%TA~p{_jMl^nV$kw=R;qr;tTkNS~MIzE5x!WMhivdm8DqGZRwFhsna6RDERjrpcxXq>0u(YMpO~lzGl6#Fkes|QZ;3}!hs*?kum{_6w=Db5hxg2paZ|2ptIcat@D8M-GEiP*IirgKEk7Eoetaz!tg*<z#BXh{0L4tkQZ234v3W8-h^lNAu+|jU1kCw!Q03#efPXL#Vrn+DhZ%qA-?FLklJD291OdS?&kNfZ+3rt0Q4@iR?ixlFJ}TvkbhM7`>Wm0xA<MkA;5A#Vs0!W6#-wiR_xxK(?Om7%kH%;al*l(zB(xy>QM)MYh8gJLO#4=d@2;mo!h(DuF#ZI4g<C$<jWdUP4;-)6M_R;yM@7Zl_QB*aFD_qda#cT78Xq!u@R59nPc(wY2bsTN6WH8yLSuxu{FK|h&b=A{ws6}|LGe<9}PkiXr<J>c^SC8?%D<n)r<`xnfHoP;vpn6L5hIro*fO%`ciTa61*3OZi>so_X;*6XAA2S>niKhK5+Q;qsNXM9zQWrIQjOQ6O$2O30A&`z9jqX+`%8lQOABNMF!(<;r=oW9~+-MSwOeY<8NU58l{;d0L2d+z^G#7dO@J6fH*gUe?(3I<d4{Qu&l>Z`8?hUy?4fc|IRyJ=FI3zip7M5{`3aX+Sl)eo|S!sQVdG2!hmQhi!KJL1TF4|W}21Ce6cZgI^(~S8$b9?{=fSnUR5|8yiR;S0CEK=Ik;t;i;I}v9;5xJDF7Ezs-c5$${gO#FuXF*1Wz8mli_IvB-MuN|K=5BHjvrUrZrB80^*Ce6&FtIhdYZsMw-ix<jH=}e;fAT9bXL`{m$IgN3S3mIg6&JDXd2hD&+_9@8HyF49F6XY_d?B&iLbg5YiXuVQ?hKJDNLc3dJ~32YboN(DC^JBdH)8brw=6)Pk!aW`ZvQdx~zUz_S4~c0RkUBU5O`OiymHSgV%`8h3Ck0kbP?7(>8i?T$x2TFc_qFXmK|o)V1){_QbIKhBK4NHsUNpWXRpvwP<=uD9eRPKQcux&A%O!`?ZR(sGy+ws2AFp$=oB5MH*rP|s7Cs75z(YUAXQgOI~3qk*PYTC5bON*Uh+U;$vF(D50~c4IXLCOppybIf2j@Hq_sSMmP^e5)d$!}oK3&})jOMI;CtFi*U;>FTayE30_r{IK>J{$0g81l#UhS%u}qFMqk)xpLWRz5m+K<rb+zKC2y|e^OkWYYb74WR5ii!{J#oVW!)2Drw}FXi3K`@?Z2Vp#^kLY#;eK?t4F}Uc5MBWL3avE)8|t_(JahAC=R^x^+-$aPij^7LW?@!^CC8OiDfVg8)M?#TsXO>hilKx@j}`$DG2Lu^URdZZBI05KiCj2WyfX7R9C4*6c%s?W1m~JagVT-?Ao_u$$uq0Eh=!`WgYwuP*{kl<{-ne>}eQe=l8lHt&brh>@O3T1`47`h=M1EZi*axH#gv1zBrVDbJT15zgB(Y_r~weH-o|{-Rd#Nl3@bF^&`2Jjs~IF^6gdj+{sF17s?vyQF79>~=7Gf?7gTLEZolWpNG3V)|V?WEgW7G(OE?@KvkpiXmR0nU2_dvAzr10!K`s&z0Pro(I;zxxQ<DCO2~MP(C=A`Q7wjz_+;GCTsf6vNf8E0Gnu-467T?5ApmdQZekzJTE+MiwuU8mirn@Oaze+epmkmjSM~&S+uVqX6ADv`4BgMJ~x{0H89PY;A)lXnR=-~l)8JITbbE#DoEqD`Pw(nus_vC&SjGFIp*c_aM_#P-(Ll{RE(Xn8#dd2x&)N7s*|bXqLrt_rBve+c}SNY8N&k6duz+qX{>)wlICldghUjK;weg#ZT0cizqszf)z$fuDG*|pfXqgYNhr>1mpWf<#_n{aa7JE^Xnx|nWU;NVz`@JW$Y?f6>@XMLF+)qn)xRGZ6_dcuA8*?R5K6-9Tb2vv{zQq>A>T!WG%8F!L*q(p%Pb%-%uMq_EE;=!kTZTC#hQ%y1x4`?*_{}yHK1W@KnVy?LmD35V@$rQx|M+p{~l`YJ(3x@t4V>Gv)OSRK`czwzD~Cw9U&#GQyiQ8JRWrmSm;a(+~l;(AfLlSA2;CIdv8d9paSi*a4^r*+N8r!{FkyeWh+&RK6L+j_w%jJ`(GPETE<(fp3gWNc82%H3a4z3*@{vvbEFX0sU_lyO6Nqx#wz<d8lq=}F_<N|)4mxP1_br5yVsKQu+L^r$y9LFpL+>MD$kWD1zwEw9Uh5dls&s`ARu8_Bv1`WVmt|n5LeQe!9mYjER|P`5}@Q!y^5p5!^3*?B-O&PkB-_$B;|N0xfklES=yBu`Tc0ne>Cn=rAd&m??W#P569pbOFQBtRj%I{Sqk;!VfX&OpkcIjL}e)pvQ@vwCc0ZIc$S@QMF^Z12-H$3m-FO1K}Qsg3moQiEbNV+vg8RHaPNqguGv;M1YRd;+H$8N7A6S>{Qv3?OJB)lqp_7G$LL)C+SNB&+v5r?NM<p}q=cCf!H)hJMZo{>iB41QK_bZ0VMPW6eXy9^0p0MB8URYp^()fO7_gaFn8DA#9L10ySIqBs(1bCbJQT#x|GdSR7nUuCnw<;OXw#)yeKCVAP>8c)Dx3;H^@|Dz3&K$NE&=4C0+1m)^36~g;|Nq(EDx6m*=mmhMlu?YF*ESSeF9)25@>vfd=mLl3!{Ww5|<C;bqorN2j5kIXxg-RCLUIQ%<qH>6|X$9Gg<Q3i-TFBE#?^c-PNz-H+=?EP~F=G=2uB@F0a`wIquyA?_|Ss|55kb%YBY>VB;QThONLUCcF(D>uYo^iZADTnczPjul&d3k6~T0G36>1Bx%GM6{ANi6#SN5q3vfq?F}Zrb;{+X^XNKICvY&fmeH^cO+<`5F=5nz?E$o5rWQR<N+4|J=?c%?S=OR7mOp{M)VK+X^bhEQx=*2yV{x_hKB7}7-mu!Zh%G5Pms2pYg|(=gq2ly(M)#gJNa2L@`u>1tdVBL}o8*qub$%lsJ7t%w9QMRJa9KR_lqXlhQrQ`v@`JOj<MbE-tE%@eN5A~#(~i<{(GxWj-NL{8rNK=DO3*q}u9oYkZPpBR{-x<i(|0K7u^BPAR<?I<tY$r>Jo=Duwq>g=<~Hn^cxLoPi4{f{<TuOcnq{$FJ!pV=IB5+SV6j<IB9KriY30t+_u@M~bJFT2@dwQ%s?ci;=+*telQrO9&&3Mnf3%j?;wFV^6|!(N=&Qdy&}%&L18T>bOBCm3X3x(@5~r?TVOl6N9}*<Q4w3fY3{8wWiyn`lCk@*(*sl?L^;iVegmW{(G<%8ddR?TwBzS0&iLhm90`rkFc*SweTCx;1NV{}ki3p{<A(7gSL1)IC((vT@MgA5fyU*#}HA=^PL^3pc0Q5X0AxSW1mWULPZgKlf$jPF4V0@=Rhhz0psT#W%_PGCK;?@-i<s+`-$Y=3UXd58QiNWV>2WOMyws{KJ@88vd&Oj{%?wR&Aa)q6GCmqyYoEKb)U*sI)<g)mO?gV@jjPZ1oVX+z$MXzU=W<jgzn;#}6t<Xm)UY4H4i?%f|$Col6@e^}i95t{3NbIHILVd#q%vi-BCcbW@jYTPw^VZ$29;$YAAy;l$R|32R%x<Qx336{_p}e4IOX*8gj(G8iSE=ab*ykR8&|Sec$VNwi&g>6X*(M*qu4w{*FA{UKY>}M>g))>7&&3|91TG?TbTiKMQmomEG-=kTzC`Ucq7`0B0j4{_L!4gMR=(LfH?4>>jnKjFO?tzw1bx;8aF=e$s3GhaUFr2m@1k^1enR(Yy!$QvOL|Mh%_L--iQVC1y{Bivr`fyo9tkP!-6I$4-y_t8-@Ipz2sVrhK#kc@Oe(R^Y(!)os7{UZR%_+uZBlNCL(uupvd~&?E+56V5>uDB?HVKE*j#{gvTc|WLv78H)=1^Fn+?xcqf;()?Zg~r_nO13nM2}rpIyq$=Jy2}v1vdxCMFsdI#ms(CVW#X<-i!@K}{$Z7UndqEW6w=mT>i8EKXQARN=9hGNcjOdXHdCDYc|WOr>B7pFPzV(-L#2trZyW!n=<yqdzspRsXBRGSRqLbJwe#PcL=8x`#24;nF~V<YKv2n)dT#!Lo5d8l~RJ-|7A`Dpl~?U+$ti6o!N0$g<rJR@7_dw#CjUYr;bWI0Wp467X;rnEBw^GI?lST(jI)P}>7D1O_CgKSn32xb2~#_wCgoO7`q2i_0wmrCl#Ytuxs<3DQNdjpm9Pu*ZZGBARJTtp}1)G-^e}DX>>DTTkWOzVm5$%K7#LD5_S@+gh;L5x_RNX>{1Nw97$uYM}}sVO=UxP09*gBoj@ZGn#^Sy5dS9evA;|j(!a2jrq!mQBvjsbbEBFioZOnhC7niwlS%d<{}xI^z9x*q}f^1k9O@txDj=7G2^CV2(CZzEfxb*G0_QTZHnT=jgU41QixCm6o|N-dz#J_)L0&_x#5@xUct>Vg)oS^(`<6EQ9Ak=qdcx@qv{b)AOD>yPLuIM;)TA3gd}xvT>Kwku42W(d-McXHGVX49ecEKKI=@3nvlsIY|XV{f-u;*lxg;yZYs>FX~X{rrWtpFbi!stB4D6CIc6w?EojrPG_6e!#7s);go2^7`3-qnu^-(!%aAsd3m>3qs&<`%<Rd0b$ne#_dJYDbvhw&;!|-&uK2@wuXW*g1Y6?CP__(-k-1U;efBzqtG3)_hu&i~7MD*#(Yk78A_d-+579w`_G)Rz^_0W*pXX_E-^+|NJ9`W;Ip7OO2hlt@+-v=XqRpGp!_9{Rk&6v)_kq1+8Ss4t`IPe>b<jKDx<#~u-M)HO?bZiMC{$iL^(d9&~X_?}*QURICnZO@T%nuy8HngFj9x?MQHF`&B#N*`Qr@e5-pO9U;tSbplgo-+g?5#~kg-VIh%QS_lvA*O4P#=|)``$o|>!9xz3&t#`XP*ftbS>Kaqi+SZm<vh56{k(Io>iIie9=WY-JD;9IRL5+OVxU_Rw@+hQ{}Qu#%h=A=*)j21dx+N8i7OyR5%}a=y9JQ@W`Nd!=^7y`T(Nc7^cu=OjhG;omL<jN5y~DmpCdBMNwgsEw^S?*4T+p9{I11`n0Oe#zJAHT!FJTR4dIy@W`}p;5G$lrzk>A<i@87rzqZx{~G;+jl*K)N+q(x)A$sg#t&6=8h`ZAb1yyrs)e$qOd$TqgyDC?>xVi3zs~{qr9R96BOO_*G?E`WO%Y-v3E&hn{Td0O4n|_)1x9+pOI_}S172n-(Ch!4wlzPC+56@aCTa20quw$@bT(41gc;oIsBw0P7|s&zQls3clp=*w89p#-NR-P=hl_!WZs^ydJw0Q9W{|{m9xd0^idlz?0uAN|b2ENxy6v?V+sf>hIti&^>fDYe<6?6IB#D*Y%VKVDZ)3Rxy=O;6@FkcAS@A3FE}9kNY+y1zOF&g0jv<t^PXg1am!rLgYUrL`OOrUmE@o|<4P79pJ3vrB3nvm~+nKt81+(HL&?Se3o$vk%S3gP9F36XaRoF)S^8UTuFD|j4CqKcx{QQb-H*z+D)*al-65+FIO=F&<FfMyma^~m=&_&d1(PsN@?X2Yy=~(wk`-wriE~?gWEjL%~)EaYVMIToJaP}c;mD>#5Wd|kTl<<h8PFM*ZU<c1?;X@sT#q%%@<ct6#hJXr`#VkLKTJ163Q{s(LFkV-@ao=;a5J7vr0CB7uK~KHjnl{dGBfZYmSoI9I)2l%5Q@xNlljsQZa#YRA#B;OZR6ZhOT$lG^pAA|OwS!bD;KfnT^tq0kW4`}a_!TpBoO6bDCT(nUFt#&EHqDH7VQ`MdTOFKB<!Tn5fyt!}5h}K0QFea#=#L(~tKz#12f2Lmu)Dd9(Y4v5kZpM=Q7jsJ+}-(Kt75ki`1@Ki=(oqBrHm+b*{mIf{S4_I+}|dAutNH33eeqqFK{Qq>X}~6R#S$V((pcvfC<WDCa%vgXvYm-lLK)rOFQ2#?cD!9>-mFz=t)%Xw1$E~-^+;VpDk=CXd5T|B4^AcA?^Ze9@EA1>e5b5z`Cl7=hgV#hl%0C!?r}(XkjA*QhtET%T>+*iS4Do_Z=K3XCf4k3#m^R=P|iMVM#)z#?x0@Sgc@-{>nnVF0?hz6~<SnhlR)$+EOFISZb$H62%tku`9GutO1n<&8CoHV@Rb^2Nrt@<sz<R9x}PMP(h|uvt`1QWv7HNG-n1^nni($(#-n76KE>VoT>)p7c#yU0}PF(aloX#?9mc;1{2!<&=Cmw4jl^oJ)?(esiRk^V(Jb1+Cvp7nOR_0ns3u5V!8yyWz&iIa#R@D01iH!k~o1WEzo`fUyT=_1VfGAL>L6J#9<I+&K$F(vY?(})5$Ai8pejRrB<b84qM8HQYVLP02u)#dC?-n;-_6LGz^hR@8RVV|3}<s1c(5;gl%c_myvwi@1;F5W3kL3*=<jlX*y;pq_UEeSf#avK~MS`Cr7oiW;s$ttN5=}aR#WhsLt@7vNJWuw3Vl>&_|FcKB~lDBN7qPYkrVQ6VUsqg?VIFsj_^xYRi-Ojh>jM4g-frMIm@;VWBo%t^y^@jUaxE6w=MPq;7r;QvzuUv%XlGLJ@RJyrbLi8Ov^CTPE9W?90-NnPs<1#+U&do5ffkd@lS?VG%6jO*`kE?j2B%Lj$4^eU_b3u!!IT6<yhq=Jr)rB*f-oR${k#NVOSvRHqf>?MODHBCjI1uvkPPM|rVWZPephG=~I_ul1q0QiL0g?BPufJ{P3mAu_p;(5C(LQVG0FlzYf7cL>t22rTtr_2q3ZcB7YGL1XHA@`%hh2jH1jio^!y+-}v{eh&>@bt)pXF_IrMfK1=QYVyjcPFdkxQ*3!{lCo8uYO4T@CI!xQ%3+VT*pI%}F$aZ^<cv3NtWI=by89Rta4SdQ6h{RcigH!pyyS;2z_`$cg#;v!{(oVvR3%tVIBv2_aTqt-z_T@F*;!Bv+BiN{9cY&8X}~NMCbIT%(ZQK{J52>bikfw*g=(cjyS6d&LHN=J$A*|q+id2m$RL|6^f8+`#ks>aC|Y9HYnj9n_%xRtfg7ql<Z`qgIZ#M^zRy2q_5q!nkRR&h>rtI9on!iTh=dhv_)U*9ina~LxPVBO;0Us`ksi7d7O4?Z0~U_e6kbfs*DJXyQb;IHML44?3{!o|U4|z!v@{-Ld)~Qw$<&w$ad-k6b^0#jfC(J>h%A*PD4UKtBONFkVbekpX{RfK6XWKFN`blkj9>&u5NZ+DRNG=JX>s_Pw6S4<5s3<~<MPb9jv^(J*>h#%HLXEaQY|)8s8hrXsOBO+Ylnjf)ss>6BuQL7<xOnOOU%#&ePr!^6iz{XSzZ}DD8Zh?%L=z!Da{tA&KLB31vsIMaR%e8uS}l}NMmNiXY1*UOer5k&L6o{Tq>oJ6E-cTp2_F3FXW$zVlrENm~7=oX<OBvrmeYH<K&*tXJrw{7{uCov+2*}d)x}CdmSD{TqN7R2t);Q>Utw=rc$OB<M)3Ot@0RGh;nC)sXZCZWQmnNV^i>Xd)E*e@g~7f;gxuS=qa~KU*Vd`oJshn^>aXT{o71vm&mvL0k{V^F?z++HK<u?6|G2@P}Y3#qIMotg{2HKS_{<>ReJM_K$nh;hSQ}=@q9EqH2S<Ty8A8M9I((z?Ya3)_u|HrhsUd>BQ;Ft+4<}nvWVM6hjOp`nG?O><_1}|-Moc1b{O}F44X61B!_=KG#X%`oktuy_u}o&#y0%bCUF<n;IfPv!I9p?;8ivJ7-t|0z;nzbxPe%N>7*%I6sd*}jxdej9vTc{S+A5ziy2xo<y<5>XuQr4Vlxx~TQ8*qb!8>86?-}@B0Gm<#c1qgji@71$D&JfGzjxrOvllz8uJl;Kmm$B+mx`uv<-<k5I9Iw?Viq<c-?{kDDr>lT)EyrNenOQ0ky_9Fjb24r>2Wp40%eegnn)C6i}E`KpmAbfq}B;_KXL<S2S>-#%Wkc7`5XOym7_S*3(@?a=_~sF8txP1;(9=|3akOA8*HPH5KjVWzd86&IMU_sY?m#FbdbUirNenbSHtY;(!b6oGMPuH5Y+OD$Vl}Hj1;erD;dpijly?l89Z?*sl;8zsWf)hdil;7?2==vyZaj5pXEq!;+Bwkt9*RvL+tWod-8aks)iR4V9eG>C!C)C11XYHcSFo_b+*|bJ_>0c!*gYtO+&~XU#=8O77`m9YYA)$V}}!7Ht<=QUZwN;s{wv(#u+j(ij7e4kQ`MXogBv@|z!MHf9dKG!O(sr%UIi%d@~vV5GShP^czi@P!7_&Abiu%nVS~rCNx+g`Bn`q$r{z!{KzX40p`PbBRr1W-g1qh&vA-dsrTmGv8PW)g!7(F|~m*xVECxF+#BnLhAb)#s!;#9(3NnyR*H;r(AqU5q7Tu0@%H|f{r6(hRgtm$=6{2{(R3xm^cyM3jXeF20t1qW163ud&n2r+yh;hrWWQG@tnigQhlnph{>T#^TA-vFJyi<-Fm4V6yW29Hvjbpt#Y(>K?qNd{_2h6CngS$PfjROs#%@3Z+mn%(*uI8c|?X5k7PvF9XdmJ!1eB@%XbE+M7Sx)Qb(Fs<SHQrD4GexzDH*UAV+vO$t!Dk-$lyMhku)451~n&Tr9ZH$h<_Y8Mbc?3!zK}O6CsY`>e>-&~Lx6FoUtuqn5ELD*#ZPw<=|=a-`LXW}L3xi&{>Jys;k9R-Wd4kUL0#$CM3yePx&>Gr4?VkHQ|fL)XqIQb&y-Nkz^KHLI0!buN=i3Lc;2tCk2pK5@my!hCs(ZcDx@L;6|^1r@^flUUiognSA!a17x9T6gQsWeRLU2O;zO|27XW&@BA0^wm&felhe6z49r>6rqf3lvzb~o^DwslKE^CFG|X~c-8A%cq|UQ)RiKDOgnCljjdi(Pn@U$7H%Vi*4I1l!@D~l!)c~cls=8q3w(#BAJ@!PwWdd57Kp4)|I8iGU4!{3(6ZFrUof<tZ@;Ape!I1^wZwf>w5Xe_=p@0|i*snCgsqEV@-afRj9!Q4=kSd3k2+g)5xG!Un6pxy%}j@|3y})K4z&<_EM^vKCBO}lueQq<OdI*QYkr6TVD%P^Vc=|{C}ySuO^0Y`W9Z31RR<q9L=52uvwSWT(<IHyVDIUT;Y6YySGRi(QphEaQ9pz-l2NW0AHlPz2I33P4W6F;`P)CA|M_&`=db_#H$R^&{CuV@w<Bj*@{=T&rmEa~&UD6ioz+VC3p{J4b}yo@u7hymStB5MI*PkT!`AZ9W8Hesx$TRr)C;i>@=}rP7jN%gx|>a<Eb+*%J8Tc*4=2v6OHLAc=|M^+4a1kbmf0lASnF7m544H6b)(8E(vnUeW*(`WchI@Y>LtelkIcTd1nLQr$0}wYUfL7q<1Gus4AGMPa5Z^KQR3Q5L_l9&H3SagYD9s~^+DN&&YmL3keeeGW>4kVpd}qjrDz#(YxZgNBhTkW_C1sBN1;!|ju|27p2y@lgWiis6>l!v^jy#rfu`JhoHQx4klnL-0A<A+7+s27g3pI9QdsAoc?W;ef6$<n(1*8ah;}K+stDD)AAPrb?Q5@dZ=2)-S1w~R9!`e*<Y8kpz~D4&`Aw0HC{_ripyKsr|2O4ghoG?q9E^_OwB)^8Uc?>xdJ|~p>%j9;@Dz>>uAJl)9O(_xy;GNeTtYt2*kwBr6o2|P6V9c)5W>(Y*T|bEj*|dy;vY}KjYjL|ANbAqKNjA4<IVBIzn(Z!c=hd*6O+-Q;o)D5439oXe>@^buU+dtxW<uXVI~*u(XIZ$1sHq=^UY(tmDmOmNCPMPn^%Ja1(kZF;N&xj-0UWHq)Hfa0nKuNcx=|D&?6aRy(Y)X*7=d|o7084{GL4I>1CjufT-w{2@t7reM<-w5`kD!j0`(%K6%)^2BgSpcjJQMYS5(q>#OK<`PDsArELPxe2GcnF&xeP4+yE=`MA4&$s9SCE+{und$K7*@01r`Lxjc?4e)MwH`{<au@Yh6KU5SBhh?;PFVTtw#;Ww)p>h?t6Z8-c+$b2T@mGt}(taqoFYM(er@5>&^bE``pw^n&4ZmJ0&7~>n`27&R&J3qZV3Xspgs!M0#;LzT``stV72Jw!tAW=K@5?|to4U=oMJ;Oe*=I+FpL^-~7hlMR?ccmg`?$P9@{tSQ^G%hJs68#}Uzdl{!B7Ii0W=u(Fg_>A8L_`<>DF{$bqD4%xJ$(S{i0Z#t%tw(#oSr^VxU>426E~FhL=Og{bcMLf0g`!kw=t!hG1NrhymjmsN}=LoVW}m7-A!E$C+P`l9Wqu=VFy(<+)NI@kV^Me2JZ1U5)#pzm7b(2VUs8Dk@5EsfP4Xfx`}??}i(nm!G3D;2fV8&JJ6GLsXqcA$ZOI-L%NKbs%y-2y)p&d6Ia;i3@bxjm7h1^5=SfJC_aRfZHB2X`Gzbh!vDWAYMCopD&}7ON?~ss{b6e=pse0a@?*tf-WH$Kres8Ya=wshqsi<e~!>AnK6lsOGL~+)trgS3q!A-Z<OjskE1(?Bu0c6!5I8er&jsDyIX>#lwc5k7fxY2W=;CHuChfyC$psn=?gMC(Lim1A|M%(GUM(h!rIX3g?Xs*tlU}!ly{Rv+t*}CtU07yFco=B<c-JW=9ie*0_BVAcrdb<rc|BmGowSpe)s-r=bx1<lNb52BFH}9A`!NTXO=18<d;h97+dl*k)tJK)Vv^bH!8qM6j}E)A1^9}w+3bC$!LCH&?>3c6IZ<;tDu-a$AlJFj>Q<M#3_}2@=z5gV%H_DB;Fz{!QZy6zybsj?%dNigWls%r;ClE0U^Qv7TN(KIzz37__tWA70(Ac5Q+vsUHR{UK{XVMRo~;DMyAg{>xcUJ(Kic6CSE%>esbc7+};T#H{r6gr$`!>@rf#=l*2ynO%P`M#;82e`raV>?hp+N(G<0y)+=VE0yF>zHG$=xtrh1n*TN+rfVK1xA)6C^P_iaLp9p5ZIx+s6!aq!$m^^y?jS$yrI-V1)Twj<$Wnv>k>68~sQ<1NN(+0s9c0SZxM4es+0ZVe|Is>$(;WGt3guar#?J<e%q<Bn{nMkz}jmVsPO6bzCNGhXZsUuv;UHo*~*R_3|RIHIb2|6mA0uUxX<hyi;ZTihR2Tw)(y^^Gi_ZRfqU?&zZ^d_N%RO<e(+meztO^M_&<fSkJd(cL)$)jwy<s1}!K-w=yy+T~}>73&_NrX!!(}XcS+URa<CsN?pqoEV(aw-`M%e*^;t_IGb4lq`n%H6hSMK!Ou#R8#eEBJ;gZ=axGXu3q&B%icNKBqNsis+D_PG)K$#*=IUi>CGmDf?Y+75!$ldwr!>2!c#2?F6@jrwC18i<nXkZs_JyvYN%k%6Vhp#o0r{ddSu|j*gSx4aM?(M|Jz<KO8-A@~!b>g~P|jCnte}PFUCnPE!-(Cl0?}z~uFSdLzuin24Spa(>3t%#3zhhmW6_D7<m}<k7<u5!wp!B4MOnj-1}A=LV$JfjnhaMn4_gqc;zW4Mi(;SX7op6eRLVE%Z#37`S2xv{ElQ(5$5T^>YlVdCwnAmI`Mo&H8CeYA;1zJ9=XBWMT67v9~akG;GM><8K_9>=i!UuKAmZ3EaB^RCw*^uh0-W_Tr84-@xWsYOsE>(Ni0>gQjZxc68_0+CCHOJ5&L>Lo0^2EvZf!TuwKdj}ieJ^}F;*AHlhig+5+Bsl#_c3xT=t>apX8e_c2>{_4artS+`g+(xfRpiVPyPP{RG?Bv^p6BEadPP`Ub^<tqEP0guD>h3FCqS{53^)i~WyXS5TuZ~Yn6yBUTad_g5lLRYMIiLG2EMoAXY6I3@wKP8YYZ-3g<k8<u9Dhq!Dc0wR`B-Q+V!-v<_|X$@Ou&MjJUVd#3Gx%;5i_EtUt~tfavh+vSgut|^*Tk(1%hayIxC@bNBC+l>By#<B;ib@{bJ7c3M!p<$9MSXv7@*TZym$5g+wvdLXIsPwX6j%&@(40s}+Q{t??;sr4!FNutr70$h)WtD9ysJP8@&h&B;C;n%WYmnWOUN(?=ute7bz5Ofmt^pxHRTxR9w8&sr7{Z0|1C&m74c$r=fq%nTiVLsn*I8?fl*?%!^+f@KSN_6*mNcOk{i{=-8mO-%&e4@*~(Vc-1#qo89JPC%VQaus3=NPn8hnUYbuJTs&0O6DUsLCQd8Xz;&dqNCjJGXL>-C6B3(a{q@8c&^?B_+ubUkLwC+5D(?*SX<01c1pWTp>5*CkOC%NPP9^_6f1UBG&f{7JKU3rA;8)NWg^O(oG>t~4djLo{_=+pH-7l=)(;>4&mTVg^A8{19{OE9KR6Il`-#zzb~Tb!8Y0IFd{UtH;9^B5Kd~>E7@{-o4&l9tp<lmo{I_q!9tUAH8VRSGjfI(+Xn5#(hx(_fhSU$*WwLK1{77Vr!c?r)g0ob{nJ%m?P!{P-KnI37ZU%b#-XAnkHq8%qzS~q00x@W-4X#<w4MXn4M-P=V2&ZZ^PsRTK%9=Qg@KcILs6(rhU`oTPjG8}iQzym@6LVzZ&G8c_e*<WB(lU&fc=viWgfHwF{+`-<k1<LjjhckmJ)pU#_o7yfi%gf$)E&Lwd>ebv(vu{QwlAe{TY)kTCJ_Z*B{RpypeoD0p&*6`NACg{HHK$bgJItygP^czPPLI&2SzYnxn4L`DOTqSEQ6Spp{U$qQYv`>tAVjKWr|*W!>aKh$TsU*t}ZqkVoP3NanLA#az`qX&#CY%f-L+w4QvJ)nqkNhjJyMXn2J@GGPTS0q^4Q%qfo#vbaWzi=2#EH+pQ<Zk#<qe5%A!pI*J0QNq&}*sc>;PizOJ>XoPF66c%c-zVThrj_5O`TB$n4j^;5wO;tmQi)F!0nri8Wv4Iq1kpR1F068-Qd>=CA))VfF0$;g33qIBtn7&<UqKU_uSZxKyYFJtKy)t;U@8OdZ<A+~|oA|`>NuZY^le{2XOB^A-fhD&AZ!sPNbQy8sL5;5f$EQHA-QAJ0X~;O*4<02Xs$f=4n)-1(TQ%`aa+2wDp|aSgqGZHJX8JMRl@3wKhyr7|BxDkan8lRrkQ~y2K)Z6KA98j<VLL!8=rb0BMoP1#T6{!A5YU*5jT}yd1I$ohY)T?#Ikha*%Co4nlci(Wb8(PC&E$9$T5dO~i-KM(9C=kdXH91EJgpIWCh(z(CH~-=S!x-FPTlEoMEu$T`A7pfO0+TwkaxCTvur?27LFYKhoh6k1TsKP>ZVvJfqY46Iy}{^pI5+os#&f~7iP-m;IzP6Hm3mV0<03|OQJjmbm<#C%PI(=#Y&~1jy9o`j5!pRx792M4@egg#2^(WuH!sqW!xCvCd4<e&=^OdJdIqRj$<zE0zrTLw*@)Vlaa;Ry<MP1Qm=%yT9}6m!A?dSN5QFRm)FMONb+O&r9gwV^WC5Xilfo&Y@_9HBKEJwF&MeeDfwd}^<sV|$4AEUqUqtyB@Q=qTx!8!jy!9A@xqwG<Y9ekVX;J(u*{wV>Mqs+V7X#0`+O{VH7<;1^!I2aChkLdGQTHQlfOPqpxe|LT3{#;o$6a9&egqORb?AHRfI!{v(e-?&kbwq{?S~-3Am$@DXl-oADoh%6Vw26l^9L(G$e}1p!sBw03{-{h=#?4V)>1ds6-KeOK(W^*|4ThZpcjG#Ll_=3bN`dMX4_@lR9TCFqvfMv__b6hJ(O9IeiN<o@DLL*;5fwX^{|WkwvXVHqjOtJQg|hn?h=dg>Wbr`-fs;dXQo<6rtq;hD2ceDF`ic5HkMJSSN~8j{K1vYW%K?{SFy9(cjQervx7sv8sq*elB!MSU^KUA-w3Td6gJPl3q*RTh6_v--kBZw7$Fed8RnU86)YcQb>9_R*0`LMH;3TV(DCuLc(=SYoDJ!CtUNZgt9%x*^&Y^OD0tJw=!aS!hYw0_pEnF0u{hF{QuynHi=SsKB$Wr593Jjb*2vPL$cQEUi5GEli9IB9kY*rhbD|;5SJS5O?dR>*)hl7?zOG%@_N?ubr!jdX5a(zz5RMin0sQp)w|G=5LvuAi{`~N)Fh_UEIS#mZT?%#;vj`nuK*X&T#Q60O_<~`Y7>;(4f|Qt`ci|OIEZOu@$?SH=)mcxOy4<_U^*#GMn*Wa9_%o-YEs|g&e0PE7|DB%Czy-Lzj)WFvp|A>IPK&IqY);aG0%pP_*2xVA`!<4cu0nTBDFj(giL3#SgV&3Y#YfU?X|(lVddm>P8I9rdgO~3Naw949Srs4SX^1n(aX5)0Xj7C0x{JdUnE{2T<(6QtOrUMX$c~g3=&@cH>**0Wb!-r9+L~ljZF9Az1<sE10SgY^Vqjw`qo;UvSY^|USalgnuklLfDw-ts+kdt84v%BsYQ#QA2=c1^-E@{C}T_Me4cMq0&8mv=`Zen1pkNJCjE8L5hf>zp%2Bn!e-7?%7|q(3L#yO3KKyq69OGqX->y6ib}^sI4gGiNsvcM_&c}A^^?v1ofMo_5Ez3kwg|{bq^AYhxeUh=45f+^2?lv%ttw%C*g%eh_N3rv<vwXjs5478gl-M`>4YHAfxT4R0$E^jz(YZF0um>B9Wa79a-(O_WJ?S9`h=@UkD6fl`D;!(83)U4NhReD&|N=i7fWNxsr(r*N}b!x%Bc|#=VZmO2$=E5ABXa3TcQ3veVl`{_1=NL5I0h`6$V&xYn31NB%A@O_n0Jvvjos@OL(r=*p90u!Ls8~wM4|JBE47vwN&TNM2y_wn5A3}s1J?Y7F77G*fOd~IACA}OnE*T&pTnV<McC?-p@0UbzU+!zHsW`b3qizLZvfu3k^Jv9D9eN6`4tgx{c6JO0B3OCyw0rS)w|0n4XC+LjZt*=4w@EAs6a_8G)KlHXFl<)Y2SZ78(ooJFJ}60x?{Mv1I7Em@Kf8!IJagV>UE-v?7U^$o3YlQ#S!BT?0L^)|dt${E`kVd*GNjmP;iAEc<)>rzwu!;i=tTf|N+ryf{c5Q%R24O~@+ffAV9fEp}izYtVEi_2kCFUYssBqCL)UWSw6Qj_H&i?SERM2=_&}{zl3vhZ6Y0inrWfjDjO}v;3j^L%D(J7^X{=5^M%h$ClGN?w=Jco-&kLCzHD;IL{{-4@EhY>vgz2GSilmSn_h$?8e6Bo%>5!&mkF}Jani9hY+CK|0_5zN{6kO4>83HQFXYpdCl9sgxN8~6<Hq;xdxb{pXQXQb+{gwtrgvx%}V*9vH`V)^dyuMA^}TfEwq7UNevLSCWeg8%T}sQ+m;4N?b<|&V(mSrv0Bd70Ol=yAvDdh3~sKcx=@sV(FAFtDMPH1mdL9N3xPS;tIczXzoPR9Q|Sd`<n39VjS{bn$bR}9Gibe)7#dB<*xf+(dtG(1gmjef*2Bgk|7~CWU<JQpNt6;`QU}1SX(W{2@3BjbBQ=LIESAeP=SwxTF_vWx<G1g*h%Av+AV0cVk~XzC$#dx!ECupK2|*&Z<8y;^L7Vav!#)Iqqiugo(Z`&OGXZ(E9JHV;;b>F%K`O;&;$l+z+}x~U7V=4!_MA?&o_8<gIrEAF-zBFG?}?Qm%cCT7i3rp_E9XSxgU3V#TEOF(6rx(h0U@!B&&DsY3<(LG<A*Z?Rv1g1M%!!6Nia*#Z^00N4fFGDKdbN-Mkq1uP!Snr+oyn+DYgw{@N1huaOfQ?yv_g`7bg-r;4&t~eu;m+8JY;X9TSaAcXcJ}aYk=qv|zpgM>e=%+rkR^y+QfAWSlpaEC!GUey@A&v5Tt7Z}qd==s&c1MH?`uL;@zz*ULrwok1(9Y?Nj?rPe-3(MtZmz2SZfhlFvbd5`VoHMYjE0>m-fk}^~|Jm3^aTOX>WmgYvNxm7XP>a0Iz`P)YKk+Mqv3BlqiU_xSZID2f13(0EzvJUE+kgkaDQrbGm98F%RE0?wL^!^}b!m;6_M+$ezEtZ=#m<h0He3N012M|pS!0OwGid=A@8O~&0H`$JLegtgHYKe2JOabC6gp|IK>**^qqtPf+UUe&<B4sHTQJ%|cVo+5o9lSCU4|II45&7P;)^Ml=ls}E;+nJU<`gY*!?Cy1Kt|JnHxU0w09VbJ~`JodASZ3SKdI>Txy%{<>%bfTd8<Yb=R*Ws2Zre{i09AOEA!n)BtVkAjD8I+y@Ewu1;>ol-U1#+Q71-hw<X0I$GoAHiJm8;gqMaJx*v`Ez;0Dnr*UaF{ZJYhOb4z<;b6b3{l<Ub|v8khYV{5i6imkub8z_(?K%N3T$z7Bzb3KtFUP0@ZV!Ma{C@_TP_e!R>WS@VGu69WWiTgZ`EF>=CqmAwzxe(k$BMnw}TBjzLeJLLdW_;NCuY7e3coeU^q|NzLfkB^vk$(HG<g%Eu1d(Bif<y&c;9X%vs3VXNy8OfK-B0gzw>P}*2kW~x)-sGg0R$YOuNzFmU`{ul2FBB~)F@Xk#BR=nJfnv#7Fl2^XVp3o@B0@!V%1cUBfjV_Y5Y5bs`3bPcD&U8D&eC;fy-j^@U++UkFioQGIhd%op0gDtlh$ph~%oIG?$cx15U~AH9;8|SdDL0q8DA55gM|)wgI3T(%It|Z(}U&%m`<>88p%IH2XYPu1?zmX?M&qASg{O)TWIAUP8vm1r)JQS1{(5Fbl;6f-Lo#bBpJr42%5Y#dE%X;w!kI7vgN8USjaJy5=Xvvd>9RYp0P*wNR3QkvJsE_=$D%BwdgeW>Va^Q|IFm>Rclct5D7|4B<Sc)=Qd?RUjM=Lf2e`J7wjMg0}c7V1qEg7gc7XG57Rqm){J|6-|HYWL-luPbv{9`g>_QYE8#dE@Esv5>G$_ZHmN;_SW#m5>lhPQ-lpm1`8e%z%q=l=h_BiI0LI%yu@Dhjojh%0sygP{gu8waVWNSK(Uvy3hCTA?Vy-Py~uvOxIdBJ0=}ktK|#Fx3@ux#t<VSufWVeg-&-RAJVvu83!b>?j_y*>F2g%lu+8@lzkc-Ck;CIBCJK|sj-Q;21PxjxVrG17BTuE2G?4^RNNN{owKLP9h(Me$@L7RPR0+G`!%53wm$d?~lp~cP5Ji4znGz5wm3!y(V6CmVh?lJ;GOo<i{It%}H!|fyf!tY?^VQ1vTp4|UDzJ}zg}~0$O}#2*gveM=FEnd)1P_{yEo)W!1k{F#GL+Mq@dc7a)dSqcZ7*Y6u_4}vgAyn_Pwnr^(83XArpohr2{mhR9bJm(j0ADvR6-ON$^$Ya{&9jiJCDHgaau!cLUbB|IZTUkT0iBrq^I$7nV4>aPGjQn=^o~eq;kMrAk$fvycwm3HvJ$)Y{NDMF{wpPKSkhpON%OCN1dxkBy`g{CR!A2CL}?cCFp;ooXQC1geW%dI~;C<j0J`)E>QFF7{!Dgt!>jIstkOn3ScID);9czh0`R~Hr;#74vrJo{41+077JRYTA^0*#vR)Hr*LTVLyGI8l?a54F+{GmCy4iLza($6G+Q$A!V(v*<FCDT^zhN~W7>KgaO^*x^dj7p1DpW&y`68r+x_S}{xK5TzedB|8&^B`uaR8m^KEz%c0T<OBl}>Wxtmuy_qId$A5LG`{qti=Z27_Eo$p{nsg%5<+N&43A6y8#cP>zXh4oeB+dsMlJxPn+?nfJ)TN~u*1%N_aaM-zX8*@oI#d#deAW3%zIB%~^gny`s@UPL3oxk)u>(^+AK4mMbVdrn#z?1<a^23K4A&M!#q~YLde7lTQfQ7aT-3oW^e@`iAsGSfX5BfwZ;tyZyXEI^=MIU6U0xNUlYKZATzxY~pp<kPo47(f4P}X#@)qQ_c{o46<0~6oK$mEwyM*UL5J-|th)f&+cy+-s)uaSCZ{TdDV6IVukyCvUnv(YfnfCN0pusOW@7^VsLQWf4@LoOBy^M;2k)ARVX`zxhoSx!~>w!ndu-~Hket}1lixk`}%RKaD~nPpjYYA&reu1!-+eSXV*o+y|oA>&WBsGi5m^DL9))$>~iI5Bmmd;PEQ?O9A~^vN}E_tSg3*X{=I0n)>B`~JO=P=AFZOp%Sa;)wHWR2Bw_;lFW!c>vz8?y1M`!#663OC}JzySj`JrXP3LZetDUkE$!sh0)<Xh_TvWLogt|dVYiXRQT)hObCWQ|2Rb9&LcQvf^w)AIb|XDM12A>KxDGMZ6O#Q2Mz)b&(78oPJji2u+(Aq`aR4BCDWrmNi;?y!iZ%U0*a>Q@#JOZ7!S%EMr5kjz9Sq(V`Au&k;RK{?*3`H^X-y?xI0VTk3QMiMC5=D)zXWMSLUro&lBcfuofX!zW!G=7hY>w9czxAN6T;}YSf}(o;2M{Y7^9=Itztr7<zz#aA5S#QqT_4L}XDkmf!rEMn?}BZFR3>{R1rUe~*EUe<;x7U!x&^a!VNM_xkEc$}>RDO8Sp?5#hiO*5UT&qPQ|pR{gmCR|O5%FL#!ap+o!$R0qZe#7+483i`D}lifQjZaHq;BT?iPT2ujp<!zM7(E-3(4E!{RdlZMTyS4#+$UqRN|8RTv!!;QZ!rbyV-7hxbdXz`}K{W{st+N$}ncW+!2nqmXA0UvK)zd&GNM0|IJdl-=U(SN5XZE`Bhuk~7gJ#)1-Uzio^2=^hKeO7DX9rk<`5u3ag!~D3=L@9o=^%ZxwX+E@q(z?!eDwphxiR7BNaD$;U1@WTE|;}igejogTbp>lQWRHJ3KzV)wIXUNwC;!d5Jyh;m0;kscWMz+>zOg!|DNKm-rwqMe3^WXov&;ppTlL{U0%1J1D(5e%bhM_!u3^mT@ctdt^o*tN*HAI0^Ip4(8YV*^-JAr9}?+;9l{1bd=&CS+-@Y@@NjH?5BH3EzO#t|jfhlvw7mQ2$5LCBl3$5ZT$>)KOIXU%Got5o*Fdo29?>s4RB(DWzkl+ud;hQSP#1HS7cVa?gP(tXtVauU*Y!=xuKtJb^ia9|&S$7T>E2XRz@AhIcjs<x0w<wwse2qi%b-_!z@Y=S<(H=*h+B|{v1YGfP%-lkhH^!ZR9Z<aHel`56<KU&4BHs`2xrB_RdNF`FsAI}N0++Gx79D$bNzxKK+VMZb>}ku;+c?lo8CGFtyDNR3wf9v%jyNhWY#Ubbq}7w2H)BQ>=9yQ={r~8Cq`h}LL*165pSL!CYy(9cbrR}9(de~`UTV`+-4N~0q-i}L!^Ub)qe2Icu62fI1>dcdYR;QwP1xo-ViG44CqzwzW+e26wx*hWH9pX0IxinzM&b*d+yH=K)bW`f6)#BEe{uqTw8<@-P;0ppOi)45rSU6O$C9pxVR1!<~?F8Nc4lXyO^YjiZJ<ox%1WcA(|n4dIL!K&c%B)mj_FozuY~*YQXpS!)1f`e1x4(P^rJWys5D{FmqRz(bV-%cafdLK7^Q}R=60nyf)gsu`P@$a*FGZ5v5=<0NB4j+$Jg>FyQ}KMZO<@+`hu4L!8UE%(MRUJ*GD4G0frSC-nIK1`Gh>;|pI)Z7U|i?m|7Yd(zKThx&o)SF<Bl_qvc8g)U?bMi=5M$V^)vxU-jg%2@<?X4XO;=p|82J1ZlF^a80usq3`!;F9JEtnpZn?IGEZX;k_b4N0FaH6Hz%2BTlAk?7ZqX$1?Lg^KScvQ)`ux2$JzR@1GKe0wX_x3ecHutPG1w8yvH$7$o(qd<HpE+`~HmiWuG$G6<aX+zngKw>Bc0%OO78cRI8Wj#ynzR%l4-v-!YCz4u9JiBE*OYOVQ+j!s3xk@?z1YK#5Z@G_Cp|XF0#4?!U9K$&@sl>Be*0a=Q=<_zQ3=ZZ<VmO*k+T&a9<J4v7U*OgO6anAcevdyw{vhi&jI${+DNB~P!*S8zraOQH_vcsMgF6@rM`GSDbgzFHGACv@GrH<F`J%p$p1EP?!^cKOfyt(<5*P2WfC7nmhw^wpum9(V@G8Ws@0%^F8p{G;d~oq%^KkbcK-n#)7G0Q`DNmJ)6=SX;GWVFrX9Znl%T+I39ISOs6chl<I(iy*87#1kSyT}Z&_<ckeERSCu2NJf#@TYp%65)^iTF^fB-j@*O@hrvDT%>GY4i2a19NnEbQF0$<bQaDiJQHK!Ba_^%^}3JV&UK`VjGh|!yMBS8T}Pb9xoi3c=Ke`@)_CqS^0v-_@U3zS9qx9wfK-Eb@-6J$iqI;IxMOLC+xPujcR5b>l1^CCFu)2>}7)FyM!UO<UEiT*<vf}Ych)-T2vOjvwm|CK0fe{zu?1mO!Y|dyU5W=Tf6k|R@UkkmBPx01C6?P-+6Qk9*w$>{wF*-q+Q#!OKP!EtSrpxa7vcmX?bH84y{T!N~v5046<HJ!$a1~bRVpB@2`d`&|!PX<0s_EYk`-qlvSv6L~)y_-W*4g7WvC$oO+>neQU!Bc63fVl*)X<G6aDKy<^QyHS3Lqd3`1*+8oD|qeF+4E$f)rz{$SNibY38DZO0Y)K;TTisQA%)?BtC>bW&z{XEg^UKJjZ7Gfi)H)k=OC}5zvJC3j#S&5V#n@Y^=Nj8;|jL(X0X$(e}O~io=pHz{NdML$P-Y_OlYO1#XY;wNA82b1o&WP<>jP8dCx8QozvMXWm8DqyFy=ZGIiBE~ubW8Yy{J`_#)>Ca1%hh_6OSWS*;r2=PIPMefM%tvnmFWR1X;p9x7>2T{!cfMdP*NeZA{fHB)>v94(p19@arG*tYLLrT^Mf*}yiw3o$N7L>$3VomHl;!;n$GF_0F}~qf;n?L2nzgR>8pUOG*N&=wwEXuc=C`re@a=xR0HSv#g^bDUFPJ>esz;fc;8>`tgP6IX-PK3zWF_Yh>j;)Tlv=cL_-p)A4Rc4t)PI~Rb{!8$mdz;GQO5^_+rzEKXp)b&$`nQci7@LygMA3ov%V;Yl#TA$v=CvsReY{oGpXXt)XE2gC##c5ngd?BDC%@3-w)klwr}1_{yab+E7oD9Z9R{v;pl16GndGKEkHcydB@a$1&c;vr*gh!s_*OgcK`wo50a2b<iHd*>~mkqY{$GvySUXL};8N-~Id;+e`KK&D*y{kH+n>I4ZpiYGoUAV8Ns*klT(4LD=^u;uOGSjiwznYC4i%I5Tj#C1yfs`BFjiVm}|W2SVvitcila@wE_#yHHvE^>hkNT0d%QK+B>vISac;Vm9_mGpm@XIv|Hx6)%zeSzS|2BBN|uf3{moTKbb~Z$0v#JQRa^Dc@3&8PB1~w3T;CwcNv^i;A}`t0TC+qrI>4LskXcJ9bPeMBH0$*w{SwaWFAR-neM_M4+|(Op9mg_$F}cL3`)hZ-cDMS@4PF^T+&R%HcCUcY~RkfdrKSbf<AtfVl(Qafseo<A%`3%>W$~ti|wA)Jkc#KI}gFtGE`hix(SAg)&HttkV5pg>E6vuFb;%_TXF2oqS_kKN=k#dETA07+1-JnR)Pjxbl~jC3tWZ`bv76IK(6e+@E}XV&Wv+N7pxZHm`N=J-`cOj9<MzF@6LML2Xz6FRpgi)s=Jeim{;<i+4B##LK|bd*04B+ucWZ{rmx^BR(uQH+HsH{INazkq)4Zx86AXdg1Wv$B!PKm;?fvEn|=?y1s&`BcKkYmA?x&0ok!m9)Ifu7X?I4ruptMb<jNr{1Q_*eV33o28T71V6mJ=N#7<Emd|q+Pr^rJy&MB}h-THHS8o6z6r#(^Y~wV1Hmg&oDQIjv?`7C{PO`9(4iV@TMC~<pvWR)et2@}*K|}yFxR{y03czYSo2gXJs=7}{k8m_*e~INdq~*d{9n|vqxTz(k!K2`q88V6UC44r=%Un2{%RZN8T8jUi%tz`Ut($fed5$f01r|&&4K780$<K(tR6PfX47q`o6FnhD=I~9ljgjrof-V9nJ}n__a%6e5guLJS(II?f28X*7)q-T-GafUHj^#Sp>I);PlY6L_l*{2zkVvW1*R2*BdKxQKt12ywfl!%9Kd&Y-9;X0=&M88Oc4E5j4bu$K498Cm#z}uAnia;z+{0tZ_EdTb<K6UVNQpI)oMaq;1%0zPh8M@%RQ!^n)nw1fw~M21+u>U{y{2rGYQXN5T)&7ki@8Dd3gKvFltxVFF{;x}$F`>>OLwo44<1Edz1R8Ydt?eCKEdyAuv?sVp~PQ+hT%rsy#Uuap>s)%8*7p}H^>l9TcbRM>2=7~zu1UcX!y_mHf77xCcBqAfD!V{O6-|9;)k+lPhnFwJvl41DxCvA1&!4gi`A$lqZ6Noni}Dv5O0gd$Q@r24uRL!_d)#5m;`BL;}nBt|B)E~XEHPAOv)epK2@p9H`!4Yi)7}UMLWB(Jy~vr0r5;@Q8ZgK_=aMOpW~%NM~W)V(v?4F$SfY33_?mHKm$#Z<O-x;8Oicq=2X2<FB5xK@oViB5-SsgBhZl(|6T4kiT^%%a{T1c!x6V)JG1D>+~~_fWT*w}tN*&Qz3ric-rBNwZv6XoMd&=*4nog44)Bwxnoz0$%|Sk<+>9mr<R%F8(ZF+4W#-0ysr06}6lYzRYL2sn#A58A4Y|(trZ(kJ0?t<IU;l`@f3z)btI!nN{!6?7C*W%E<RK@3HRmnHvT_h$bBZWVPhnvuYT4&4TQ(<-3jV#vl`FHW9$lf7iHm`l9u$f*7+ME28ZiY>5Oz8Ogjb0rk;3<W$obbW#wamc+HqeleH~?;&Il6wbr^J?b4F(Z*u``EI%hnY>H^)3bPL9U-vsZq{I~t~7|Ssf<wq%D%7EMHBtVyTFf0}9)_6AAepPtD^7))>R1PcWdpJGCU4*b@E#)cAFE-92uWOegmXnfd7PO}rXHAv}4(A%mlS<uSGI!lBr4<Y9l6D7X!dTbZ6kT5-I%>jljpMge!+IyN4C)B8w&VqNLX#sV3{`sm2a0~(Cr*>8@1jT}&ym+Xb4KhD?`SXjqX%{U;{rLwRxihrnY^T^spX~&*<?w&VX68!oIxEOm(6KG&OFDlj**h;ULNC!-|UzOXLL3cB$K0n_;T^ha(H}-xQW#XsOV9kFbq`T{+iWtgR&2tI!~?Is$7Z_#u&na1c`pGq~}~xqT<_!kVuDFxK(4GtUcUV>y^kxh+~3=+7vQS5+ay9pgGqG)hvFmu>5m$9wG~&r1B$kQN*V+OZ~(CL|BgpLG-inqjEsAB9+zAjMdi>2!&p?PBl{ll^Cq67-Dqp(-}tr%$T>ZUJeN~MkCLv!tX^EJlpZTf{>bV+i5aqSe{0`NQOWqU;-jy$cyR~;u7@*r*bZsdoJXSq`x8WCH-~d+fyJ*JtOrcltA|c=YfJ}1^=STAck8xedl7!NMlxu-V79!=di(i)YM0yz$0sAn&#4@WudifV%OA^v$Rc45UDBa=~AOuuGEv_?J<hbZ$HMX+7kI<sD;49N14z`g<d=Qj}u1<M<z~=A3ZjiBrPfBa_*dwj!F{@JehNnAdECOJ}savG~%#T=afbkXU#03JmPDL)aQa31GNymUP0czw{S37S%X}I78oDV<mI={w(>KVsLYbx%f=N6poSt$VZH_x-__Z^+PSr^TsxUaq!`W*Zm{2yiY$Q!q=4cj$=kgL64RZ!T`blx(?Sb&j)*q-jBRpztaNU%Ql2U|dT1(;G?_t6Qnb^XpT>m0+(WLIe<mts^^Zut=?D3-Vx)h>Z}6h-1ctLv%@o5^foe;-%}4a*loej*$FOuR>LD_$XA~ueH#UN9TRP~qkZB=ZM|=14kFz?aCJQ{_)0V5!PZ6u4<~*LydLZO<(0*u%^PtCZtCs;3Pj9eK0#f%@%<@Ou%!AzRtUva0GW^{?E&&6Q_jdoZjM0uzDxEVk!&jukUs>*aX;LC%_}UmErnO8+spQT~l%}Xw5yovZb+kf2^Lg!-#T2)H-|EF89~^1(0uH#Gc<v|W#Pjjlsy8o>A^}BlNQFQC2>{9G*kA3e$%HNH4v7XxkJ0*0CBz;T@Ig0_JD0jQRctzce{jPCpbYH*6lko$@Ssr9YQO!TFU_CA8!IOli&=AZivVKhWv^G%Dme?PmQPyxX;(1GSL1>?oV7|GWO3|_P0`j7T24tzzt4r`;Tc3s7B3XDiW3;^b8IvejMTV$?Q0WQD!CQ7#(*htE#C!tTGlg^PYfg<WCfox)(=ndr%RvC+nb^80n8Ik`NGsz&@mw9+R6oIZV*dPjf|>&9-HboHVuu0k)FrSL=FsDgb1|3!QZPGBfv_@<pzNlfI36hI_B@%gHug?eFkV6B-JE1$rN4xRNTA)sx~*AkBG8`FA_UYMKEZZ7Lw{-{KuOhS8sU6-UO7;rqEAmD@;ZCI+UhN6xXJ8P1j1LOfzh__g~|gsHtUpL<L#P-AGWHit$cFvc^@OlObrb5gMT75k}lFCuU`W^cIypn&e+&!bx&nG<cm=w0mw&5z1=)FqIzjhPgh{rTmy=djhs^1`U9$5Z!bH82T;kz0%6hvyl`9U-p_=3xor6cxY#IAVU=aZ$5ZsB(ST`XEXB{>(0vGj=w~>l#C?V(u$(^F>OQBWQ1rXeoqtvf{fL8bnz*yfIVtXCGFuLjh$ZvL0SNpN^ureawgFs%f?76DOiL~lwcB*P#piU9B*Nc2xKxU5`8a8fUpNX>$Fd7bR=rvSOG^MXqsm>3SkPm=U*vH6pU3Pd%9!w(my$@w$AL9$=PegTSg2&x6NbGz!*FKCU;+?By=dA6A7vHMC}2NBSzJjHU`Ubzm^SIQw<U^sx*~S`lobuT6iXzfHIp=8$%Dc!<Sj9`Lc9hJvj0-4Wgo$aMC<5-2ap-%fTs!^RE6{gIs#!xHAgd!FO|oRf?xd6(lk34T_VR_B$at(_kNHPxbiVi2a<YFt1f@^Bq6nKuFKIWC8euQTOw(p)`M{jY|I{n*+#cUPs9#Xk=VvX2`!C4Xp^V<}Gf{Ir<?1GXAmE(y*;cz#xhAc=70ODCUknGp1z6XPq;jxlBJu2#~RtSlTE;v3Rn_o`#+iHAUya3Xr=**3rO#tm}OA8PQTnUCWkZ7L?JN5z^RbJ&01NtfSuoyk$F<?yb$8Z?*!9y7MPd(K<rLUaqwZQOlyj6zd-uw(5)qcxy9GLHDJVU<I2dLb5G~PMm?J14&H>2Q@7eN1K&v7|f-S5^bm=4)XC`wA=rCcT+TCkG2zAInZh*4`oxI#b)BDWo$z(zKV_TDG1uZ{(-_`r=9&xgN=*?0+u1#B>R(x91$d7&!I;!Kj;&=g*f}JcD=%>HMQ(T4tCCLIiMJV2p`GI-q66Cs))XX?B-Mx_P$Y1S9SCPy}d}-gf_P~ZJm_?<ZP0XDdlh~Pcmd)ikwVAXgApW0;k(lCXkKhVx^?^`%GY&6iF8eBI^uLLTxt{r8e!UNBj{owxqwIlKRVMD1@P8|1?9&NmgGg$%lHExAKn~2`GIgtqUFfg(J)r<sW~9e9Gu=hy*qX?v=qBC!MBcU#t|XTB#i_Hs5_0GnG!kZCl0&iMF2m`c-t{#{mD!t8_34no&8u`^6_1=X(j=^>;sc-2LiuMn#Kzu++J@g(`3-P$5Q6*^=``@P6}4<<8^nJY4HOy5T`vcofmV`m1|dw~WJ$da2~ccw?}PJ_utpd47anC4JChz0{muK>D4(DTPpbPawDW2ZKl~Ho^t;#qxAC!O6kjoSb;;$nnCf<C7Ca6LZIb3_zO+Lyb_eb}D3i;EXZ{Me<CG+gMf@z+#Gdc-Vp}S*meHL|D+v8FnjCJFPvL0?e#~8DLPM!7IlLY_sYl0~2s@E}+GPFppbHUO}geqRqxJ<QAQ?th$LA;Plma#W761qDFu{5dlf8rWs+lDC#yAGcnUiLVM<E7xm6^+4O3vmx(^<m$NtoLS44r%$c~tT3Axnxj4n~8lxO-<&>o)ofvv;{P59ZM^C=ZDh^~srwU3Lskf<WXnKUXcrBYtB;y;@QR^aTTL6FFdgJ6|uF8pxUXHb56%hxJma#ipv~R0=b3VgeB*ZhUJ{t~t=!OzEl-t2v_KalbA%KQw3X(~f({|vgso>r!mH;a1B?m<{Yc{600u~~NiWsyu8V>EpG_86C=5g?h1;lDs)B#^q@mG~iy%r@{nh5bWREG}>*ueky8g#*wSh@}kY7A+apg0rP?jyD<fIZ|v0ZXONoI)+7(n@mD?YRgz1SVVDPSJQWZUQ!!FaaZ_*efG>jrvvGUP0gd5jrT`{$br?5q=HbEY^|UKJ$W4klwX0woC5M<n_$Bu3$Oh?aLA<O-U+SV(&ydBz+|rsM<6NE{$C6q+5iuHealr&op&1fLQjDBndp21ESginRcdSjk|rYrAOWl26~N9XOshIubkH;##D)X`^XkIoJQxCYN#K_OzD6wSX)MF_{+y0AygtcfOc5DAm*N(yFgnnd6;DT%4JEQ=ym>h8=WSkGHE<M!?cR%3TSKA*z8{Q@#!*~(oq6NMbUKL-$FNVjKTlurOw9f?(HSpGwW<UVxwY3{_n%0&9WgKLq}BWv^UL3m%|aGs$GIQt8xlD_F6VJ%@2-fDUf08#C&T|B|MCr+^78p(TMa`X^MOQbpKNgw~-vCW1$t3JiC~itr=XL=`u&e|NDD#M!sw15BsH)DOv+(CX_i&FNNhCz!C}h928BH(CIp{^UM51UYnWqcjfre_RV9bG;rIVAI@$&X>w2X$dgNOqYctdrR3WjgNxRYNTS`usbr!}*RK9lN=D76ijbWu3~UP22oq=G%GXme*EJo0K{`<xK`7_Cc_)pAIYw&ZlgBAPmNN6GA)7dsGHZOPHrB@Rg4qFPooM{Z9CvS5SGFt`AAD_PukwIXhB76VdGau3=l{jk?zQhF09$usO=C=9pB=Mcwx6KE33nlJ5EQ6$4tcTza6Rt(^ML3mLYxk7DbLsDTxM;`irE^oSwcWJdmu%PIh4V>(F9pGL@o*<rpRt2cg`k*@=kN+q}56#XB<ozh?v6R`+z_it2dfcbNehGMI&08Zj1T^lr6MKzFOuUK>NRpl{7D_VL=<avs)$`x?#$w3=1>87LxzXnCirg6PQl#$wSwqiJKDPwX}sIV{Qv66}HMko=t?wW(!m`YIY!Y7H2TVedpq%o+3YQ_tTGe9&T_?iS>(*{aNG%MnW_3AUiZNgFdMP26^l^A(u!xG1b`pHMT(xfkcgb48XYj4aI8x{9`fA$@Q)Zzy9P};YeaL`y}gaBXRUc-*xY7v(xEKOjrHCuX>$Nu3{hrilU&s5xSfIW|=a$0(^qQY`@7e#K7WMeg<wT#sMokn0?7QcWkB=yD1e>N*hDN$Yozh<`JVe!7DFl2i`$HtJ1Z}6eZ`E<&VL6%_tD%WsDhx1nHGq+L(j($K<!$Tjpyd%P99}C4*3;UgsJGvNlFIy}ad=GZtY&ScEwTtH+JGB(oe~^Q_m(bgy6Oez=4lr0ATo6`-Rt9!($J#451*j0Cb79#n|oB|CrlFle_mPNyCnNfZ8I1M5Ea*L#vEz5TAx=pECgFu&Q`#)0y|gf-QMNfx6>Ql}v+Lu9QCG>o|?Vn*PWlne7rC$*{WNuZ3<uHr)zPqF^9w3fM=WPTC?IM3M9w~Ri~_9-SQ_$l4cShd$us`IR?vhorh)bRr9d0QfGXbYd1@++%7(aEQFXY-F%Tr!%YmWJAfV8#&7vP0OH0bUS_$)I}Dc5fQEBU&`n_J9f3vKO^t);66Waq8!sx-lW=p7I{Ofh0mn-g`-6vk7405*=lW;&){+Ks`8X-gI={VbfA`hq-3VLWJ+ZI<Z4^1Hz@ti<@!nj#CYeKTld4!+rz<LE;!vpLNY>(uiYO-lUMLI+u!Z{Zsl0<}_NVegt%!Q<(?0N%b)iXQia?8PzWmTYS|}jxP>p6Gg-FkTSQ)GrQVBRcjvjgCB`Slr2DpMr!4;u{B&&Ifz{?t}j}OpKs!pQ7JVa(*3uy{jo`TiD`gTJho(Fpn%k@8y9w0m+ZutjxnP|%mAcuE1oonb6xe!tTkrh;qXgX4*C=?nOuIXS*6G>3cFHBMBPL}7dnP&a1OHQ<}Op>Oz4R;57<f8ZH%1jSQo$rt=62!`@hj_G*5;35Ri-OKO8-A@~!b>td^LVOwXXD1LgEkwbY7dqgWC&17-O!?M?{g`eo#_d<3zWjF4Qs$lDU-Gh$%ryiV5>r#q~{hDMmg7DJtpb6ueVXt-44m^}mVYyibe?G|45ZTE1=$}7cN)H7#R%8n*xDixB*nPASbzln*^QK1}5;OEHI?I9}jMw&OpnIV57E2X4mDrVX0(U#F%C?-QWk#gJ4qN)BZG_b2e?{(3Doa!7#)w6Qa`YeE%iy7tqX64M~XA041ETfY7riUR=Nvf@6?wreB?kbcPJHF34dI6<;*G@9LE>9)<XHhx<1{1p^=ogn@v=ZPGQuoEn3@67!Q6pioHY?9*DweDF)kKg4%jg8zLR$pH6S~y->apV~-&?mCwNB9-PFYB&cWKI&iN@qgZE9A_Q;p!{+sV#fKYHZI#2eD;;fZ6%pzG7r_31>{$+Fn->13x)KkO~0!U1p>v?+Lj#5}X}J>C=qzM+78lUvm-l@!FqAX0^%+r;#Q8O~DZb+<4VPJof3Ry%*bi$S|P-+rf)^Ks51il*^k$)xN9`s(7EG#n}+0A9|PUkG&`3m`NmDI~=U&bdG_dYasxy*=02E(g^?WVCapR0*ew4VG%q`Gz_{Qe2QyGE&7OtYR7lnnooD&nDGe7y?ZNe;AZsuEBL#JN-Fr0tLTEqjIK$LI0qynx?az-Y)d2mL|o$5#K6=p8gimU-FIeBBvXpH%Dw?7u)sme6%ms@t8Gsic+e5aL?(n;qyUijj?lJ7qY1nETU~Hvevv!3&!Lky%p`{nsZ9$6U~c7H!_O^vjnCX@U+zqdJjrRE-_D(8A-em_ku(i_YtH1<wLk*bT~V8ptVKR3fcxfS|y=ZFAb~L(rekKuUhcs{f=wl$$+1~8_0SsXS8kUNqmGXIy|P|^*R@~Iu{@53+#rrZ=`Vmv>@lcv$edtx=p;jw9BD)?Z9=0!tdO<L>KJZV{N>c;%G#&ZOf)q?Wm#;0i~if98j7K>!uV(6MoeHO5KM=jupt#B+@>`^68A-ZPK<C$M0_a+0*CKJnEgvC8?=esaRjAMt-V@kfFvGNkr;$NSsugBBAp8TB5y{N3681JoU-gXE1GjK>b#uooVru+CeOr?!J$PGVlF6&P5EmvjX1IIC(s-E1N^Q_-MU#ym8CI*ZX1VsvY?erWv&3$0A8SF87urZ>n>mg~X1TFp1w2R=+mbp=>|_63P^^Hs)6@PAI6c0VIw*$w~?^mv)o45POo9Y%HJ!DQZ9xcu$+nCdSA&-YZl$yVtI7S|knaIy4VcfDOklBe<vdWfV74>a<KJZB#eCBB`*w7IoPcl}4sz(FN^bfTv7ytezXFyr&hVg()9aX$Nm3E8uQR>Qc%!B$u*Mo-a2dXBl(ZL-|leg~#9UbGX-XQvIKBIWsNp5zXFvFYNl3=7(gBX&kb~scXs?1P0NJFCur70PoawgyWqm*|1h*A~kZChS8B=uhnws=e>YWEf;&=Bl3tZm$ZtA!wGYT-=wRN&ixf-+$>5SXo%H%X;^4Tt?-Do!V1ICKn!}3Mb)0%m?`k1PXq&D{~NcF&m(iGRCoT~KKn)p)d=fWhz%P7?X_DYd%~{3nc0m7F1vv+!T9EZ#{0AzHpSkiX)@J=0EmX<D3YX}I+s@!Kc84<8<NH30h&OHrt|(?#Nq7P-UGuY7mP&XX}po<5RpYPYqr-K@h=3C^-FOdn1lF3U6JV;QzRUl4&CTdhmM85jwI}mhL$@EbB{!0+L=0V>`HYRz{)nwlA7LhICTtQo4om4&vqxKahlINN;p{l97iqygfX5+)Wxpptfm=4m+D73=CeWq7~H)tmWeowgk)!5)&S0?qt{wWSdLf{3>Ii<>kIA+Ehe&_Z|l<iRvl1(qaBdr;iGM~m&nw^hQwb~aqW1OwD&pixI<1b&Q;2eaCch-Po&CT5>1ZY3>|C0@bAtUBdxj87dZ1lgU(GB|EnMdyMJ8jeD(c)RpPFhZ<^l1b~RA}7-=G%J469u>R`-0nG)+?kqOI>=|sd50H~BR>bbEB0OshTN>*WllZt)60!W6Lf+fz<ruHY^IyNzxA7js;D3{>&_pFJM^MY9U@4rJ<_G9e1$ONHN$BTX@?BP-yazf!@$h%02^$dwejVGevaa3P=*E1BJ30k*s_U{c_r{ag9JA$|+M3MituYOo7=EP#`9i*CUAxpC*ju@;%^Z~IlMmf5s%8NzZ8&-3$j)#i^B>e=T{MbHTD^b`)9xdlMU4lJ^)TQ7^4yjGE{{?KEt9+H64C9ue(x|Qeu_FAzjG<z$aNo3=A}UkSm#Mgp>P^bs-WeaPm~G))5O8*;L>Ed{hxNEA%IAR5JjPHNW}d?@e$4jA3aar3CE_t9<2jq`f77s=s%~|mHqVwEnT!%@3v+(r_~gln6V#k?4s+5=nM68iov@l5)d}uCr5@OnJ;Q&j)=13qoRwh$J1}Mp$+g9QBKyeb`wl3m+e;aZM+4tdp|Rk{Qmb+gMih^0fU3uoSL~LQItKMGJ_bh7EJ|V94D4T9X;7vlk8VzDc*(s}YTV?K>}yOS(Wf!77zhtMc12$jjcSXw)OO_z^Ro9oS@_SoC(zqTVs;KjBdMh+`hbp%k`6OePJ2&bQ*w>*Z%c-xjR0HNDe_=#xk+0B?`?k&3T9Nst+op&+Ny8HC#xQjNBNE_%k_avajv7W=EqWtODsXDWrICWDOt_(kxS{zTJ5|Y2ftFT&S8ozwDnOj@XuC(R={mMU91-yfczvS6{pJ~y{pXhY*bl*M$RtO<}ix8DmY#If2e!+?zXCPU-*AMg_6D<ORHWnak#XVSnOkhft*5MB(xn=)zDBR+19Zvsgi6b813PJ%NrVZlN17mCfQ*(kkFI8Yrqia?6A)mdA|wgzepba3h#U_^Sb7e6fXOm<Bk$(X|1{D<(bcXuD_>O)*$y0zDQ%<ql*^aLDNXjsL(r#surh_tRJ#-|MQ(-LO6YF+kO%TzsC3iN}#~k=hmjNR+wF64qhQc+H1?L&Y4oTS#Eb1TQaXm?s+@uiE_Z#*SgcadaqH-(RcbURHQI#1+2-0aJssNbPe;@CkLnagy1dC`()S*6h_mXk{`G`@URuThigVVhwn6?5aVCVl?(H0)14Ze+S#?~a-~<7*`cx>#Q%rM!KScLe`cdt!Zl9?fMj$LO$Iax**h{gQp}aQ6$c}KSxXcRfOYy&=Fs>0CmNJyVw9w_t4DtNk7&Qz#A@hha6*0b+Q#te$Dj-n@*1e^pp#zvIJ3XCMfMvAo*vw|jusilR+s9^_uuiS=U$pU@$w6Exc}|yq-On5vp{L0*eG9D)!!ncYFlKM934?f)T|EbDJII7s1{o!i>*bn&RS7SOd#~@!B-os#02bNg3tk)*?YI4s@{35w={fThBTw;U9`V<9zw}^Q9j=i3vd&%_9&W~AVx{NF)IBimlFYO=pkO;;3bDXn@$S#Rh9-C+}UJ25v%hs9>IpNt6yCf)PYucwnLq}EGQ(G*+07@F5MC*5LO-Jk5JBn?uCcp2gbz*@4L{8!SeBt6xgs5onCiceOA?`mCLOQ%SN(V9`uoZL^OZ#8|v9W=O1(3y$m$>{=X{g5cWJv59P!HTpxULi~4wDLw&>=x7>3y`rz$RhTf6O3~t?(_wIl2uDC?^zHvn?1l=Q>6g{8|V#u1#CEjklF2|ND1k@KKu?_x!{Xn|by<pos7T6V<5B3De7W)DB8oi*#R3AXrq&KSqP=%_-{7Cjs!+*d{7&*FHWJdGe#hg<)5(+26J|kMNwi!(aSK5MEqYBn^)!1V^ZD?<RkF?2TgJPRyhgbFlErt(0f9$Eb6SL2kUOXXof*>ER^eFeeE;#J&cwIPHRRVUa29Mn3JU6A;=a0?e0@AYOvYJf!QmB^F`jIY$YI&_6=~9SYgWjb6Zjpp_i}^#c{F<bgTvqQUz7)z&NL$|Dnaa!``BLamo_UM)1K)V-?&w=gvbAnBe+c^zl_Vjk^&mpXB`6}7AdQ?$BPr#k>349w`hTI;lfR_3me2v*Qr3z_hyT92|IW?*%^mY6r+#&Ud~->19`zfMdQQ{4sufSA;ypjz*yN(&eBCo3y77&(gY&y)1H7MdiH(($AH<TLoICpB@uy4A&mMpFm$T1e?Kz<8FZQ^{*DtEx58nPgNG$jnir!wmIQ+wPzU>d!_y1{I@C&~4pKrl|cxjV=y(Dh_BmeaIwf#Tr4PL(qUqd)k%##p(K6f^Uf8N5PFkp5S=h(-)1W2V077B@EkH?J*!>boL8-M@JFQLLLA5-*==vN+EbW%a)+WXs3ru(0vy!)5pPQytC#6Y3}!Hwg2f{f@FbFchba6yL`sl!B!O&+3RIUJ@WPnyBoAReF@_HTQGtJ@BHlIM_SN+>O$Xh@HLKmvyNueao5f?eJJ{A)poMCTamBNpM3I_d@OL5i$kE$WguWb6y-EA$APf(VbxUz#_-b#Hex6I2JN7$i^Bwawwx3xXQqvk=#=Ua&czI%&nD!yD&Fmb)<6#PAXi8>H`nVtY7s`)}hrFJBXHOPMi;1JZX`g!kSWZhi(&f4IYSi$6y`5Xvg{VE-tAp@rkX9jiW(D$q2X<B;$ssBN(G88N62cL)FU2Baf_r{VoKhnKFQU+?S{ppF2=TG$ZpZ(z)<D@<qNjLAy19lsZMYSTg^%yxppZ@c$y|F1XyI9&u=AJzkq0q<_P_Ff@(Xr`zFJi;gABUA%tS}0cCwR&$6j|N#>S^7DYrCg|T3qljlYO^0Bh{Zvm=Y<p|Ewg5U{wy94q6m`J@@}LY75o7cckXNgdjLDX8uwDHS3~#0u9+@lC>7!az`CF!oh}utz{@3BJxD*~%FBkHTeZ3aGl4ZvVoRz)Q)yLev+7M?vMbPfh)+~yMqB|{s3qIHCOc!bE4yr6EG!l6C#(Zqg_p9#AK5<}4+HjWquj*o^(B;7<+sFn5++)8PDPUh^*yqnHqltUIS-*2IEUF&^##|w0{hK#POK{nuEd}3lhA9aF*fyO0m+3Dl))<_NecqS>kF!?WkPz#%H+B-v##z$<Lg#hotpCWYPUSqO9X!|8tpKnM-I&s1tl|EWG(c-4$LysSpquz0t%0i*NnqY{o+r;p~?0Swjib=nGpy?vDWHT)f>@l#TT6Ov%vPrFo!cEzfMtH67+Q@f2va}FPVE6Z*?YCG+*n)DP1&4OS+Sx4LP$Wfc4U9E_-NcRqVJ3+nlaL3Cygxau`Zyg0uK=(P4SeCORB&88ycd3{SH@T^a{#+sv06jZ@{ylEoCIs*k!q>&=<{*RSV%Y%t<OMX*E5k85y6&t|}=ioe{IR4%&_QWnZ3CxuNg^LPYfm&MV>aenknByLmhR)G=ao<w+%%Zo?{w%sC(4o8ys`Q&0&5Q_%PUFs!TGw|XRWG-bW)hvav<i}H%L0wK)nRvvVp+!xi^-wZ&(MkM?1H;8|@oVUgk;W9qk~ikYztYmzjaR!(k8jDEahv!lKhAg9PeSoRuoHwTSTI_>2q9~S(lN=fb?>$`j&YTs>~Q;Bj;%uQD+!Yk+eZ+w1C`M5{~RJlB^V2j1P@HEDkNMyph<UOrPl4nBdC_&JRhu!>wR=P;WPa#Kye5m5j|9Ri3m^JX3~QBplG!(9a{Qk+xrVBrG}%Z)9S(j_dR=xY}b(EI2z$8vZ`^T&xb9zpAJ5{63D}RO+)%bb_EA;QWWfmig_+h92Y8NvD4nOH3*L^iY4em{Z1nUU&Zu0)!h*K-wXz!?xZ<E)(ZCB->P~vzZduocu}4_qU#q@nP@i<1p`fTY6ueb5H$(AU}BFwHHAlWD7N+--w=1rcK5G!zhx<R779S>Shb>ll#P|$XDLx4^;)CarIL71VTPBLUmS*cpi30C=uQf0FkAq1BVtF6NHQkGU(8TdQ)snl`3u-JX<fr)AL<+tcs7_JfVQc@4bX!JH{Rk(N`Wf24Zd9YI+;B|v6^=Gh*quaR~)x1(0Jy7R6%>_@(gfqx4j*Sr+Vd%xGlC`V7XO1O1s`uFvXEho2i!1bdw!0-7tywCmI*Dlw5oE-N>ggy|)=AG&h>kNa3W+*PG&~uo;o-S$;@y)#I}-%$1&b@x)V@GK%~ni2i<e>wj&W%|HCwz1!2-@b7oe{r&D+h2n3UzwHI?sSFEOYIj<v8ntCQw-Z99WjuRFqY81sy(_!J%h$4OeR>bzvhVL+9`5`b|BebbHYv-b)0O}`#p~M;uZ@Mh@C*kfZhH?Dd^h(wLz!H%bkrx51fx46COXQ*nW@a7%zw#nKqOlEC`A|%gJelK!3@t|k>k1Y_5Rf@Q<7EN*wC4*oyvR!ezsIqJN5d`W+GHuSptBU;#5C*<Zw=(qj0H^J94<#|7PQpoSV+QkvVc0Yai;=4)hBffx{#-l&cCtzCsDc70fWEeLm0M{Pfe;B4oL$x^@t|)_1!EvFm}1&+XLOoor<>G+rp0fOvMmgQ8e#gLZV0iV2D0-t82U0BXTx@K06Xwpu2b(8CCA7{pVD{!8FYc49<gl6^FkOmE1Jp{NgJUo2|{nvfoP=;U*=C+12|pLp>lLZ}22I`w0J>*iqd!v6UkG4A2!6)<B8MeN$y{Yy8&Z>lbSbou`6J+}Ctze&i2XaNRbBJGMmXnIP;R{MUryaWLh!1yYy_L*$E+*>rZJo%J4)BrQRz63kyho5FJH)c=H7^KMzKHn0JXQ*3Q^9<q~?#$qw&%%4Rhnv@_(g^mJll^h2|HlR)*S>L%Uny4dYcV>Fm@j%4za;)c{mi@a9$w`shA5M2TtG6HrV^BbrnT5;o_C35Fo4JT7H%|Gtu=%&1y_|t3mqD`4uh*V*?SteuggKCtmi%zGzRfV_5?$2gfYc9w<%L-mIdLShW(HymYdU1Y*@|UE5r)~vp%Ok{P}{oDdQ~rCg@hO{3eI)LQXx*_B7aa@zlV{7o4%SJQbAGFs4s8x~GFMU+%S*>y=Ws452@fcsc^*XQfTW#+2Tn!{66BLadYe04%PM;wwVKl_tAxt=4qlYUl=9D7@7uyeGLh{ZgO+*kWqocggJK%EQ}oopN0WLOMv<5a-bAqj)?gNKyvS;6jpLKrVwFuLLhZyd1oox4Vhrl-Wi4nZybbegc&zoJFM>bY&Hx&5iM$DmO2w(Qt$q5;%Ntl^0U7x-tA_M_<`Dik+z<s_ZZrW3{{s<&}3C>rGuS!-4gS3LQCLQ70KdEQ^!M-_*3hblR5=#6h5|DMnN*Y@WInOF5WsK-tml9*U63H-b=@yh;+UzRvrr+dI>cbGz1+5HKcFH6UKtj0bsM_rLf8_A=yo5mL%<`y9nIU7)-uBM0OaN?O{$B$YpJ0Jylm88{FgYM7Js`mW$pgV*n3vY%*NP->}BTPRn~l+J+0MM#@lgLkee;25uRiqvK5$3$heT54&1OeU*BeW}43Ct;f{)Mmo%>|{OA%3j5^h@jqr-fPHhgbvwJsPE1geOw4}-sPM@6d#^(nth{K>Y4LRJzIhor0Qc?(l{XQ1{Rk{FO+BQjV((`?Z$csBz71A_m1CIVouVPLupY;q4%OI4x=63p#f%6NC(989~wakdC-x}^;O)XLi)393n)Ai5%YV+4Wug~yT#-UMH#KNs3HNV@xQ9^B~4xgg-a+<7AUwFr)+5^TAF&4TT&)G>qp3Z!!=u9>L*mLPHn!{sWmILu0Qrytnn+LMrLZK%axw0+0$z+)tX&g6gVs4NzBXxfX{NT-fDIuF^o!MrCM(;fL1A}zk=6wzLts$R&FO}d>CdN$2NEOJA5kUr16?j&P)PKUHW5;eLADoLhD$9cT2Z1zTOA(X|o9*M@X8llrW%~MDpcHQ;h66D0*jbLD0$(^o|6PoT^APWf%d02b#!M<TJBz?sWwQ>&_84^&^I7N~?3z-FBniD`D#;Q^D_MJs9@Zn7AgKF{~MFk?_=vKx2LvqFNCDH|Q(-DgE*qifU+wl{lhA?BEz9c4DCB5#AD~IZ$rc9R4GyH`gwAyAM6cyvXD?NJ2wzn{V*rNczZxBn=RE<~uZ9rw}jkp9iN#exbTgu|t|cOd_gH&#yEZ%jI50?4iQ!q2H7by;_`N)8mNEGzkSwL^Ks58foB1;}SRH@Vcngs7B4&nmAvvqCly3y50pkVFf{^LEvE)wFNr^v!dlQP(BPg4A;{S!+u`8DHi|t8ggog`q*kz<zYp-TT=SxP!u@gIc=O0WFa60inp*4Ar%e<UMTtzi&vRvAzfB4*2k_hGoBv7EC03!GKk>QgA12sAGFptd>sO?3}kQS?3j4|?*0GR<6;Rg4y@;y=(5`l>YwQFxY^p;5S#(5CmPa8%^;dhHm~i!aV7D}UTa0rOV!c!km67vLm3%qZF!~9L#Q%L?iqi)Iy^$OcmUP{v*GNfG3|{zlH4|eA5zn3C=(Bg1C#awdz9o03)o=Mc+lPPu~y-c285J=^uZxh+D$SUb630v<zkv2Y)Le(qe5t0sC~NQrU_qyd`=_VXN01ylvAa<B6+*4D?!U%UgT=QMyH`mDw_vyV-KKdHc-q3?haMJ9m@JCY={z&YO1OUx}X*JnFkqLvy<^8hGWH;D{U?Mkx&AJlt_KdEDQY)9Fh@vqcV+Jx7%uF#938eXhILB{qKeg%(Akb!Vv_}wj^!omXm!cz+FYA3_$2niV-S8T6{M~pBv4y-N{03FKs!xxp{*=#6s1ZfLeh?+_C2o^d?M>tW%hQQ3>%1#{#z=a0c1eXCm0U$knv6?4J<p1<*?^5%WX%KHj<Z-P%dx^0j%HaJw#t)~8AYJ{+`l*-I#>5!s-p>t=`gq{rhOexR2W{(YBfhas0wuu^$^mQoH*|K_o&PHB_scs)S0orv#fm8%*Ol%X0pIUVj3v(P!iE+)4AaY;qN=@}4$1EbKb*y=2o8}Z=?rV#!SEDFSf!x1{{*2RBwhbi)`d<H`zW?wnk4}I1_iA0OzbZ~1D{3}QObnJ$zRR!WuHS@H+U=A!_%=s_^9KAP19<}t+#~cY1wHk>LVe6X?^G)=C7QxGcYcY*qh4Dy{$!--SeW4G~A_;BVM2FxGkt-HEWP*d?OGe^9D1rY+nWt+)itp5_nTq%imIOitx2ASKvrqEoBVVd!&eVE&V!2H)BPkwBjFss~P|z|J5EM(kjI+Hgm(?tMz;{a|00J~*AQ7ubxwUX6mGI5q7ViTQ7si2oD1eW201pW=znq<!V6-Sc$oYw5#0-%K%(BLhjj`it$RH$zNW76b8)}5)68F*JwF^P<!N`RMb~sh3Syw<CMLYb2OVOr6xahSDNA6|OZa-;sFxZ`%*kJ5@;2Q%O*Q&S<@kLNJWynOAF)-PUYi9SK^dg!aegbPoU=3Uilpp4-exhNoSkS*0;9m)0reG8-_ARwN<gP9<v>n^@Lo!f1GKGPu?tlI@r_Y-BV4x6vum^_Oz$suwb%rqKmkWFt&q=ifpB`M0IoFs|@e#z({z>KneYCs(p6U1}n-O*!MQtp=_{=)g1jLI#;0>^2h=G_@To6vyJiJP*2<r?38n$`bQ>g<y>WY)7#@ex#=R?~)(H$i$>e||u^h;^sxSKp=yMjHj^+@q3;P456Fd;QTEXm%6jro4>_TbZZ2Y<bJ@3zE@r<i7#@?db|t^KR#bP5)h<${O-)4Okg7h@!U0<K)9)(bi7FSnFiLoNky6I<i;5uAyD$6gvBHMVC)iNFKHq`(Em90fkW`SzBCs6ZKrK3DMKqC}jTsI$TK3&=<yWJLB>>cko=!iTH^N{*b|+iFWpc`9XbaCTi@NAm6;ba%Jk^Ez&BZATb6UImHVkye;MS>PF$%`wU3GPDr9HEnx0V!nl`zFI0^ZIlDYZ2^e#8g-T`K_jB4tPRfjKP)mu#OWh-G}v&o)KYvnWhNBf9#6yH_DFFsDU7aU4l8JZ@dK4Fe$qW8CS8x=U+w~GF#^&`C|A`X8|C&%dGk8G>>$4EU=blnC++QIe({7XlsK$8pm3Z6-Taetbs(m@#vDLad}3y}BR1ZyIXU~=V$<J}a}+UjlK75|iwpD!-*AZEIaTdH!1AJ4GE$Zrzs}Y$_O~w$&tI|Fn)y5Mv%`#H3Y-a!QG>DhdOUydsLL?y+yg%ENapCa8bWTvh?H)x)z0Ggj?fsZwMNvb{Z2?Cy_$iX`0`>cgO#l4$xNjT-kBw#PKe{ECwO|Mb*fwI&@V7~=vT`KEuxu$x3pHkVk4eif$L_jmwH)NE4S?uc4YdO$A5AB#a|yMMOe^e+*<^7Tx|O3xmBnvZWM1o)4f5lYm4;;ojdU4^jf*z%TBwRp!0s3h3S)GMo!ks9ca)r(a_tCPP~ktvb+bd3qr@PEw`E!Nu8%#$w9}Rg<Yf)rRa6=PZmeaX9mZyV#i6o;D*rL*{d(tAgE|Y+7Y@d3kzZh2=CX;u5@eF2!kScu=VA3tAjp7(Pz9u#~{Y;!Z4`J5-LcQvi8Se8<uksPrbX~Tof8j9fH#t9*P@eKUBl}Fyrcev1vbF2wo1RDq5}Jri$EDw`Sd3o}!{NW#d-Nh?Bf4c;z>NE=yxIX0~IzP+wL>-?}9b76mm|sqR!Il=jGH>Wzk=127Ap?qy&lpb4=Vl#L&qbF^0?xU-pQ&CjDQ4Q6Wmb$Y}MW7Ry9^HKpI9heGXnYuo_SZf&<TM;@Xr5NBn#(WsIzcw0RI}q+?O(nf0F>yGx;y!K+URNySW~_R}-9>0Cm<>iR48H;TXDybIyP?-db#n?|Fr|MoIU154n7pO|f(!8ZvZ?D@F~>l&B(JPv5Clw<E`(RDmF8=;Dn#C85i%0>c6Ot%-j8AFcvRv##sL6JT)W88#o`P>%S${Hp)J@nk1JF@*XvkZpNSq3q7}SSr}KVu`8`UN25^~~e|&_pw9xnD4P+M0CrKDuG(k+Y5l0&}<j5@Rjnj=+?%n>49VQO4H(@fvCnJ_b8gqvqeyT9D&kZkq?K9F+&tY+5GCM$mj6|-qV^?t5eK9Z+#SO|#MMuc=Z~zQ_I`IaQNXYbp3mPihl$;jmfiq%8cIN`h9H#WQJykmz$8H?Y<99dq2lp(jirlu4Ujr9JAEzpdo$OL*(X3<E6bF4)Y&y((q{n6;dsg@TL)6|cT~+m-RV7XfZay=6@AgyoZXe}bSS<hUI$`CAoOlcgDhy&fOligT#jD^koLe0w0Lx=IF`NJiTnrU}01L*x7uvMGU(joW>uJ?&f%@Fk#fXjM@!{}5Oxx0)r+K!ZW!C9e%*tcIk_)Y@dz(X%+vG`tW*E!^ox<0wD&q-C0ld8Ud;Jp)J~AzV@2moE-~X!~5@OuRMYJ-{m%A8Y0Sp%eKa90nY&B|!>dm&0{i^lyLbD}K$VzuQbG(&#_Ls*1&qK({wPvMWqd+U*;s6ufsF7<&N-mttFQ*+iKHXcb&(AmNr{sO8=tG`Q30bN*Eby+Dcuo7v>Bh8>JsVx?X45Jl=En+=&moSTv|NcDv5nOM&fXG|I&Tq*6@{ShU9p}IamyVD<6txeyRI4Lv$7cy&l2fFBR{gT^AL1;AWMwzZVay7<TXWGnJ-SlLcb(<aCmKOzdUw&5u2US9_^U?+KCEmc;umOq~Ib*@57B431y(Zys|9z1@)#G&x<MTaRiJNIs%qS`7oYK%_sP2U$6#hK$*ek?}{Z6hsgE8$J>FW+<-x_sWLT8ByEnq(FbF_DOj@5QMk`wgO9MAnt2xNVa<dVzJdN#rM1n3Iu{Z+p&gS1;Rjj46!1h+4*|r1hd$BmEQz$zB3CJR;aep{FXb_oV8@jNkyn;Vo${J88*>Feun)(UojC7;x#tNOTpKI$2=}VWz2<oaW3%+E(ziU7{eBRF<}r;d6lg?ZsOo|ojsf*HRBgg|ZkoAE2@00lp&)P*#>CQ-a068a9{Z31SidUgY_;C$t&|&z3N3e0n6I*TE?)2FTb0U6TM(qD&>yx5tFv5g$Ln>YE^Mx@%MIf4^_8`;UOi0`6Lik&9jJ9;G@#q&^E@qCM_Jl+*o$lUF(B=2K>LdM1H#vftFFeauwAk<(UItpFuCFNBcqKjR?BI1RQBI{OPO1^v-fU;YXZXg-@AxrT;wm_%s{fW5OK{1v+ICF?Wt{7mj#%4XuR&p0ywxmGJtFixq4T=MibCN|Im7+Px0=%8N7uJ+X+{Q?8zMU#Oy%Q+mrP5xND)RMz5y!SnSNf)`lvBVYqdSzJqvU-KcW<3@;GG@^AhH4@|e{(U{R86{2A`>8%{;>c<D;PSVq#UsP8OcYA)Z7keFNJ@M0`|EEQ-g>$iYAYNSb6hOi*9Fo?|8&|B#kct%6I|VKbd$6c{9vCi3_Cb)+FWtQV@7v=j*5mznZ0g8QmcqVgie=vy{dn%c2XGa1(88j-zvbWPjhmPj$1ECXGw6&g=A`!N@cmoEOECUV{lw!L^5dyP_8PTWbGMlsIoLhJ1;}>6%IO~}lS}0_B2qb-5d}q0X$DYs@MQ;LnptWkW&ULaRML=>L~VQNosE(16!tXauij8z>9x={(T#<G(x}%6uihH7>?E5%4w2QJhLu{Q02)rOAwblkaYA7!4%s!Ks0I;3%%|@oVn>cYWlGg<Qzat@H$KAS!F<R1!F#t4k_8s0AQY`bzhyIV#?c|C-I{Qo`bq3L-2J_ul%Gb5RrTKtd?}-6TqLWYDuux$6e%X|T`XHh))}xDAw-V1+NAmCuL5r^hjP!z<)95b2{WT7U}EG<0s8SDci8WS>07$GlxM}T6ognd8Y$jyEff)(yczAIc*QCc5p$bU*4+s&i?b4`lLCK%$((VFum(4-0_r){&6TCjl6AB;?IqPE{63ZC7?tat0G)seJWFl}IP!sew|(`~fEw(Iy$|5+N(u=?`lg)4Yy9B+`)P+w*G{*E^es576LUpXXoP4SP+kl^PZe6$0|gA61l|YW-UI?aTueam!^H$9KeVa9`TNG3En!S{TA3b2=Ubin0=RZcvUW=WO_?O80}@!sfM7y|4|T}Zfmk-?W-zTZtMRvL8&%W6opWHl@+ZyMn_NPyay<pq)o_R7$orgDZ}2CLlXq|(``JH8@ONkTw>O;dT-k_K^6%if9CZI6apbGUBMf1z6G=2MKbT~$UCIhc6bf8|O!@_YpP7~4LIy!g-Rw`LZ1#Y_cQfR31^bZLf)ai9?)_a=9^0y^Nl_zF$~GngQ-O;V<1AV&63Z^y*aAAoBvFdZ4yRPg;ONR}tPuijOdWA`1flk36GFqPVev?-JmyqCvsA_J!ffooGb$Y9Xn0g0ag0{ygo}<)@8C~Io4RV%1JsrCxO}FhyC*qL<kW^x>|x_zRwl>L@Y2@)*4E(jFCgn2U@8Cbae~DrMtpSCh}kW20PEkO^&JfPs>r$>gbBa<y-rC<A~{m@3-OpZqlzU6t1wh9^Fz6xM$V6a>S2SkTt*JLWDJ;ZI@2Z(fTSttpcDMI8c5{<ttb*idV;B>F?-Ma%<!vE2XAlrCzkUr*hc}-KqS1{n~f|KD#X(gLb(araH2#1F81c`aPx`|_#8LORw!QPNp4WGNUMi<(<iqKHVdbQbqgFDzrjL3@9*;33^uN)VxozZ0HIec<!IKe%7STS4o3t)lSwd|8KHF1JNjM<8L`FGhD?$|bw#LT6^d`*{5PuaD#4I(kh+Mw40gsoK501h<)2ES(=Ge80;O#hmUyyORkWx1men}!702m$mQ;CJF1K4M+C#zXAVVk>j^VM`8U>~&L2>7?jPBt4?%@2L@yyX<NC5bPzEsMvX#g8CFt~sr?1I2QM%AKe>LsSh3nAH)6k*%5{WHnYK$xtR@Q7u5k=;hrjE_VWp~lY7$J0OatAnO2NFb%^4HEHC)%UQt&b3X!dmn}vON^j3gL!*e8#gOl+e`()Sx6OUIZsP$r~}%taeugtxGtIm3=S{I<6x9w{oNRV(BiYh?d$t*Y(Pm3p^%Yq8>S2tg$ht+klg?_)fU0NT)d#x`P)%bV%$um+gi#UT)CTgE5i5D0QhH}Ol|3${=;ZQ>Pz}@<uS3=k$svT3dcXe#^yRFM8F4GqC9k8ar~KM&!S$1kv9dGOZu%7Y|O?m7hqZJVHqPm%EKg;tr)BX4nN9ZpHyy0ZYL0lM^ydw*8IgWkIDNoS}YXv$uaNji9w*-K}nP7gFr<F)pT&haFv!x#bsAfmw$5ZWew3dYj!ZIb^K@{kcVd6=UF*D3d?z7*ACTpp%U;N#{vuXVCLX4C7P)%(9}H3<R~^?lgj4AUaQ0)pGq5~*uH=^qOwlSKNYxREl!#xcQP*+uMvfWqKEF=dBf6{(XY?QzfL{oo&kj><sKR}7+1z|G)|D~7CQA}p$-9cji8vO4^kkM-?Gm1k8hpS@@i}c$;Jq9O-~|luf(>HyPkO&AXjb41Zy`sj6L_D8h7ebGcso;+1M3{kEqjRw3;OJ0LWLM<(A3XcecNy9a>Rsp;C--=2CA}Zk9yRdWgcqXLV#)njSv9vzKn-mNKYr4?@GDgik<Cs7D-NPk&*#F54&;4vJe27N=$)W64+mYE~@V{@J^*e1=Lo+0>dLv6PjSI(Znm8*^l0KGTJirNZwxCGmGY<C5GOzw>0}x{%OvcbI{a_{LDdxg?aQ-)U1)s0^&;#aJ3@)D{0OM<QEp_s+y#BiHY2&sYUKV>oUcbvIE)*Zeb`R%j50*RT|+wy+S5@9$h5ZeC|SC2=Q3jA|VNYg%31ND!e@KD#2zXB#dpAFlG`qH0Bns@}sJF)FCKGDoVfhK7YuZB?ax_QNM<{3JK#uwZZ7$O*`0tY=KCfi6wEc^O4$p|E}8X4a(HC*)a#A%S+UgsSs77;}}`1mOtL@GN>Py)7P`AoGvJXw3MSUTF%oBm0x&%;D}*ml-$5Dt2J33)U%uR#UkeXTbR<5++I=z^IMi*&DpQIoVn4lYv#)c<NNT$)U^HfyTIVDpIP@i*)&Tmij@g^!SV*YS-}_Q4BGK@`~>Z#VO|o6}+Wy!Hz9Z9^#A`D~$IMC-V^Yz*w75_=IxiBwQ?L;CO!*@P>yUeWnvJ;UXTeUtS)*xy5^0`$z8I*#gCN@Q3Zewd;@@I8q7>=4Jw&nu_9D)TtZNTGA3>%RTm@b;@gTQUc1W`dQ+4hvDbb55Rizxbqp&WsxoB*9r`e>jI`}vv@n@I+4}|7HXrEp!o;os>IyDukwKM?k{nlJVnzrPKx<5_8VG5Eb#$egccD~H$`_4B^=zP*sFx*nkKMOjIP^Z%*?8|9WIDLK*_Dq3YU}_G11!<))CPj#~|%4BvtwvKr{VBUB>QaJM~D?6>9eD+4<9);uwL`$`d1tcR+jM5lD+T#PPZFr;V(8AxG7!$_|Ek_fx)~N-Iq?nc*ECxC%Qb-%5@b0;4zz?A8e8LB*9rWIk5}o508c37!kh`m2Jm%}tBx?vyKjU^B7pA{D}#dNSzdMjXXjSn**6m_#hLZ?$~pV6hLM$hsrGWDXK#9E4LDATKe6o>S^C8zwxcU3(rJ3pg`yf#%P8ua|6CDY2pq`S#0q1ye+`7`{6**hT`hlm3kyf2v6U`-@QpAR*hT<KgPs$=RI<dQPm6hwt#>D1)zB!*ubyTVJk=eeAXMs>dxe@8juGD`$oiQ2>wS)>95E7al@ecK3$oubA~8gy>1|6QuragVXZDc5+eCth>K`M=(FjVoTi!`~N_OS^BC1dR$V_u#O7K0A1=rJ^kR4ASRH~&`2*;R(mn=WE3(+7~xq63!!8WFGLI+{dheg)#AYfr=3*px<$E5GS)S<Ul>C=AvP&72fBkV8*STEP-?2=p>qB~R{T2ltPlA58cETS0Q-S@b5v5VO*3%YQnHr0Ie|*;JhTN^`U&c-Uu+2S^6o1<yETS3p7=t;fCX~s(ki7vT-eZRkTR`12oQy49P)V{bd_At@`q{4;Si*^KbWr>rx)s99x3(>QuLYO!A73I`w{XDCvKYV_Y@a##tAQ&cdnBL081vFsESE{pfFOC5{arRvn`zweiw1lH_Ry`b}g19M9YKvg_Bzw_mRwS^*SHCBJcv>=S6Kac<{rib<(7tBaQ)M4`U;=!y}H{j!Zpbkyzc;5|^|ziG~GnwwV$wP0bOnd=qOx6S?`dkO8#PfNUSD5*#02QMb}+*JvsL9#Q=+&YIR5q_hO23?q)u&A~g@SVvah`D_0*3}aphwQePYl^+eoj|MLaM%@CkhvHL)9@95>2f}+o$3x>}h3?8~!u~}=j5fnlMRuijIDYvoz)A``Gh8p2$ae2`(nyd<gOZD9A)afaY|~V*Cz3n(TQU{IBXc<NpEV?1o)0;zX=&oaS8=|i<Tl};ew48%ki_MjG`f(BRGn{v>i&E|KJl>3(w2N!1r@{oKzASCif<yDfC{iTGqJk0o&{n#GPNo_++#d$CAgYU@AOB^MV{2ENfV_W93#`4G~?rTo>ZB1!>uRfMs&`ad(=h|Gs>=e$z_Pk%_anw$<#z=o$^ARU1?U!&7P+Mc#m>282%4<W$EbivnNlMBoyFN&%b!|7lwD+epvyZrmpoY;Y2XZQ!8D;IM6PYQ++7(6z-q2wSY{?^|YE!`@SONOpf*p;T)3T2JL=g)XJfyf3wk^>ayAf@H^-)$xvY1!cj>!DBt0Je<CI)K{D~JIp2!4gp^Mt2P8KtoB|i+Mzs}4(U{gD@rx3;&^Y4X`P3i^UD&2%Jrq*Qdw%fFbqM+1IcH|%o8dw}ub0n8h28RdWmwW>7DQYgO~2Pc!If??so8F_PHM;M$&`>AZzW>$iHOlENnmnJXGzMjGiEGyrzBze3L5V^HrZ!&TcTTdR0-%<f}a{e)IPRurD^M;Wxi}FvXJmF0K&FWKZPO*m~$KTO1+1Vb#v%?QRQ9A4WR34t46N9dbK8Kbp8y&^x%!$ur9WQSxa42V#lz4xMlJH%Iru9>a_`eYga>dY9;IaCZ6FJ6bT(^O{Rcxe$s^1gsDQU^(6FmjkI2)=&`PDibomdXF2uW6mY2QSwelq62<YOR*hl}mJ(XmXXNz?U8j1+am*8)MCt9yTE?rc+t1FMhlU<0nkn<LvVqS1oE%7aLKtCh3SeDh8`#Hi94{DfGVZCK7#_%@FaZoX#Lm)W#E+X;IU>kpLJVl$a@ej!YZ#lf*Q}YSZ!$6uPix?k>~{VF;4XmeLe%rsO(=C1L0Fpdx9zg!7lHx4xHegSoy>&VRSnDRsD$Z;3*_4Ab<8)v*i*Jts$)NM=rQn`?!WmZCHNeXKKVy8G1i0?Qu&8F(#HOXN($6JJvW<~q03=r@b=c=+I0Y6gyUo9PdV`x{3%lA4m5O!2E-jq>J#x{-x+IDvRTpoaKt;D{YUX+c*}VTTqzXu=AM~+LnJmsdfLO-ga`iyIv_R>XisAis@(8rj6-6UowAA2TtA@QjS9mycC;P(txH#Q*>upLEsYZ&=5V&9ClW`HpKK#PfV|EGk;R51cCS->NN6CQ0+n&ua-baz4oH57#Gda&_@LhHpu38le(h|=N-GpwA!}{*(B99^E;ci9dH*W7#|O=no-Fuo955$i#lbt}jvSqH{l6v8nmRG{EfcH7QEk!+kCw|!)S+?;SOONoUk1WVRE^pzufE!-iPjWMp27DCmz!2^|KjD$H*fwav;R+f!_Ch)@kT5_cK_<u{vY<j=?s60FiG#LZRJ5Zw=FLH_21RyJA0Bj;)}??nS;7-+v-(8)+(tR;;RD|Iw?*8FAYEc@7%yNHtg28M(^VlP(yr1N+EKyJLsLykdi;!9c-Q({CU@`XYMPR><E31NJ!&COlQD{%x0TpVWYSKYnYKeCZZY??~E$QVPt*-af~o}SgOQgA`<j2Z%cvF!zXT+TVTB(sY3;W8q2+SJ?o9g&iUgWHC9kx9!+ACRC3%}LDh6y3>l;{TC{D87%Fg>$^sa76aO{7vt>;*N^b(}=eSW`K2<HF`#%TSQY)t*RjNBBCX>>oWMDub<;Hfa)kuNWf$pI#mp4KV?k!~7szgK7=1>vw5nc~JF*5}QrQ%Q8)E?|Dfb${eTQxqMU#@on&QKi12y5t-$Z<Yqa)vk#79a!Vj-+tZ;ah9E)UIoA68EMQ<|Bg#tdu{+L|4^wD?I?8d_t-QO3trXGPm@=Sxqj-R+?ic$WBlFL-^b7PYS=y{{8N`qWBsXejEP%?psA!Vb5n-TJ|63yatLN#<)1kpp-=G__-HqQz+00DHDb0?{~KzzIR)^a~Z)U;pmiuwWD%dZAzahv<)&5<U!UIG1p>EBKT*fsI*o%a-m5<CAeu^xY4eSNs3MJz3`|VpV+QfmY9VYUEprf{18F%ByebioRW}$tS}Xx9|A~N@tkZz5mI92;nhkOB@&jDJ|C>p*!zdpY4rWfI<8-8$n{E>%cViHG}=&Z5osGU$+dgLH%;nUERFy>tzcg49tn$>zuY|{bWqFS0QW}xzKBM{r{bxVdZSuGbixv|0HgK>K0G%~H>saZJhjM#MT<<6TBO+|-XyjjeIi^nDVV_qApkdVz*AHRp~-eunx(~Zr%Fc(BiGUI$oT0qf!Wa~cRy-uI58w?N<Y>_e8!C6#iu}=U0&(-I0{5i4O&a6hBHk~t;1D+$_=qF%YuQiiv+>fz)52GJEVt8q6>mL14o_@g3E>avGW`Z*9whJXS&OdcmmVt)`UwVrMJ0u2dHKKU_o6gLiCE!eQ>bB$w(!~i~WPqd}F1%=vaEFouB}LdH?czhT9}3MNvp6*Y~$>X1>{YSK%h$5Uo&o<>v7<&t!;YJ*l)8kt-7e{UaFA@-mc(D-@&oTDe;XtYNAI8mW^)3VWx{Ajyh<r8mz2UH0z?d>*TL10tc&LK(`lmQ6~KM!U`)FgFTq1AA*&n}>|)k#Df&W>Y9Wm0Afg(s`Vu1<cO_Z0Kq&UT3zND|B_dsqSQfe=e#zG0J>zGE^{%Yd=OZ`oO-I<sDO?=(BRt>y*tZKFtW6t8OOoGqXpJJ%8-wS4t;-`TX2T<A`q5mxcBNk5FjZa{092wHQ(s8;@ZXqe7F$^aMqs+CPTG8jJ)VMgVnh<XT808{>PDZ4wl|b8^yrP#DL2xl$L$@fiwIVmiyh_@Z`b!S~|G)k)-7z{I4EsO+JkKA<kbI<zjUt3Y`VOaz8#T7avw3dRHMuT}5}O0m9imeM+SY#~Dh9Sl8Z-j6bFBB!)V*)OFMA6VG+&NaknLave3oI8{uf^3eLoJxkFUD_IavSWn}u5=M+9OTTdo_+4M-U(`>sEr`TQEp@L6^NET9O29#LK-7@o9HkH^LI(4!E)5D0a;GZlcKSlcZE#%I3;7VPWIuagMWTY*F8zB*rZF6d6I!IWRvTnFY>o6|AY_n7{KR|`TyQ`R%ab2pr85X+@Eaak%E@OgCjy!Eb2qZFRN*3Al-!H0ia}H7B;Vw%B;Ymh9B+NnN*D6eeLq_(%0Ve!}J70<mkv9;+g#KH0uwi&$_HZ(yK2l_TqwN3RGr0v$Pf*GBQM;4hqzL;IT~zm%x6*c@EYhd@Dqu7P;=JdFjc+n(2bm&Q@SGLlI{Sxb(EXn{T2A#jFv5-8at*<vxX43sD6Xfuez!$_84gNPv#a1su$C!^<Q6Dkx+RYCR&khx<llKJ35d$;fHz&4s8Gl?1mJocA=~ESFBzF{87`0i)uMEIt`Iy|;F{ycLfHygeMd*@+Y&iHXSnko4Q$xIVn|ujr68J-->(^-JL~P?u>N0?c4HeYQFL^A@3qVS@a+?oMB(<Xpc9pzYLMzKGB`I^>Y?<`hV~=>g`zGxRe{*TlBhD@yS@kefx`XK4AW&Ee}i$^CiijI`a4vPzUpvxI)6&@LIYqwNnR(>vTo`e0(y&r03jkSqxP*-ADlz&C@oO7eg(`_(O41kvuQJW7g%dIAd;x4SOH)F_Tb0<t{XU`=+1H#RdWG3lUz7okx8=q(bs&jFWZ#C>pS@6x^0JK*?(|9Jt{@ycCo;lvOCA-)TyOcj@~2N#VvM+0eW@c9;l+mTIF_8YwXcddx$FTR8b)XmQrl}x5j{Et6!!v{wL3T7y(0CNDP$x?;&QYstKF_xoO;RVKlMF9!JuihPgei^4|=g-4Sn^0<zqce?RX$Rc?pEd@c?0R;EswhQlTC6D`_*Yp-7i<|<IWK=VC3q;!iNCT!5x16<d_79DR5~6$%w|2v6pgc!Xf;y%J+acvfKq)3jI|k*u&6o}a?NsEh^4(V4?kCKG=%nCZ>)3#Gw!u8@St2reEAwATR?>$@v4<&VvQ=KK<exdHYC<?-G^K)dX%vAAmV1|PG;^QL)XM|qXZ}qBgrZkfvJ$vy29@yrHY{$bu`U;^emMstq#<}EvyHGSxk}W#JPp2bN{p5Aa}ZtojXlZ0JI3|Av~u~RVrv;&LpNQ(9PXmxwq2AsXli6nYr1M$FMj#ImAr#8qWh<XDqPMY?9-)>Dh-#AHb;Ixy+(k25Msh;EjCea;@7fFVrk3;IU)KiOqtFu6kr{`q=SfFCUwIzBGIC<gsUuzc6?FWnKr;62;`#7n)G!Ie_wtrbnQ)luL|@O$e|?2CjVKS2n3=@`NJuTw>(LCX|!hfAdQqv|{=j<fN_h*2r0sf@(Sku;at4A6qsRHmQjF*e;Wk2M7KvI3qqIzYV@RC)hd>nE3DhrB8KA9corAL|@DBJ-#voeSNsX5vul1W-8;GE1N<R6BfsQ0x`r<woL^E%myeN#Ay;j5Ll@2f^6*|8L99Z&4;*>G$f6*Q3X@kfY%JI!%K1p7`7`_aRVdS5{gISg>ovSF-nZOwPXc>Nn=ukd|aACm0<u}`%W=r@JX7ARnDiErEotyAvXyp5Kp+QqPTEcrla^kfdGI+qS(W)hM<T_nm&KO`T!7&4c8%6;rL!{KIx{Bq~GT|ScmdIgjEPl2Rd+3hA^OkAt{*hAn|q~Ou|@G0y`k~)U3G8wR3|Yk1i<Xe)?@S<fNu7L2ibbAj;B6$-;rYl0pFaqKAtKpU5(v(Bq=c%+Vt5>coZYjaNxWoJOvY{wuN9u+SBFx~yotabY>|$dO`>Lt2lnYoynHkU!O_m6vSims@QmHN$L-xB+52sn+OVmU^A?GAq5#HatjEgN^A;A*!4;_GF5|Mw}{nnaXCaF1U>fxkrm(KRoD7zQWAG2}E(3yoM6Fox_HT0TopyRs{#prh#wA`EL^&h>{g?QbK7hZ;w^-^S^al&1kXQU2N1((X-{XI9WMp%B?^@mBNgte5uTEy;@(bcR|!k{)8<^bOqzOyc1SkU(O?ZH5SH6oV%j4M(w$BFUGUaI9(<0qU+LkV|muI^c#!iSVD-dK!gYQ9Po=QHP0q;i}%8dV?Q8vZsZ%dQBPwNfhMLk&UDU9A{Rt6HVd;s3V3>*az1nsGcRKDGl|!zwIF<epwwtpu(%rts7Ca$xE!z3{N=2<<PqoWIi<XOzDPOxR;HF{&grb@{kim?B<~WJI4}cZs66Q)Iv!FxbtemnoUqmozPP}ZmJ~aW_yU<eg;ET5cNF=sR9dHCX2%r62MjTDpPn$@Pz4R+%W7vB5ybS|dGnqP%9@-0)v*&V|5E5Am{h}XweTa&1FV!YjiSNWt@h1kacRRdEj|XiSt1O<dW;NpX5pb-S<KzcR`4R5$<RmI*pzlj$e>Zisf2_8uauMmrs@4lmo<K9Dn0<wy}g&#muNdI70q(@xQpZ_;%yW5i)vS90|bf+AP@!OA4CiIrgCKot$G%y4XcF}$m?s=stbaPua!GZ{1Hw^$ecn0fFZR?zRNFEKs-5f>(eOk?bGd6J8KRt%+qMgXi)@nIhqF54f1z$GT_LXuC6S%yZXMU*6glyYJ}Zl`h4|-A{n9eKIZdoy1Q6D^4R0qtb0mK*~i0Fq7UJ8t%(uIVK}{5J6){<25eRc5JwIdo!6QZ8Wdx<FPKePS+dxhH33h~<ec6Jf`qvBv-|I{r%K=4zyHM-p^mh2D$WDPHsu3V?)?X-F#71Uj0R<Y%jRcz8lqi?wP{vuf0(MH&w;5;=mbL2Eeqb+#TxT4a<I{XXODECLyhtos60<KF*ty`Io}XR99j07G_@nEk0z>)ii<4>r|Xt`)9o|8#a2_5YvjW94_0?n7M=E)-e|8a$Fk+=qwN>q-)xva4bg^d`b>Hg^2!*RR#s3JMNB>_q`$b3xJ-v8v3gr|Wu64+p?O4=P&lGkDN-2%A#yHq0GB-Ci4(_Dj+dv8*VdjAbN;JxCp&Li7IBBrLm|YV(MJ+w%G{SidHNVuJ`qe3UY=i`o~>4Ab+5{ah#R9B6)kI3$^=EGJ8?xuE6h|Idg|4fy?6PASUdgll~}v|^1aw}80J^YojTBW*Ob6y$Z4TDxwYYeqA^Stss{rs=|Np}*X(p@U5vM1TJOR#oi2zkQMVYc>H$ecwrZc3OyDZ{R^FuP+X90VKS;vHN6eVr$WTU$DX&xE+B~N@F++tWm=-(_AR*127A&W6=EWuyl;yE-MAGk8>f+3-HG7kWAZuw&JzDSwBwOQZd)<N@ZK;p*D!GnT)1CtzL9*(du9(uA;FMK(;MICNE1r$S|FLqnz4kZ<S(0Hb8u-cS0=48^FD9ue%sk=Iz5Q)czb0u^k9?J~t%;KKsCCy@!D~5_d_X!+$2=k^sswu`HdtL2=`0G(^6^46)zyD4Z4dr(Gc&XQ;g$?l((ea8NqvyStfX(J2XoVyv|c*-%cuV9+|idyCtsd@`PfmE_Mnj&A;P@aY@C@BGt;Tmj?HIfU+HCnRvKqY5KLTdFp{2es%Dp?(<)Cyb3Y3@<U#D3=qIy`nm>#UQ#DeyS48aPAZmt*P#0-};j7TIqKqN{Y__*IvmSGEX8-M5`<HHp2W<e3F0ULh4*$AMp}uFwS3N;Bd36sGOULJwkJes6O0%(z%$Nj*II{IAD?wXBUb)2Y)B954n5<#O@nLriCh>ucT_VWSRJ;unpK`P|I_8X0fRri#l@KeDkBo%v_NxAV7)d>%0%1oIT7(nd;)b{I3ZM)K4HzrS1r1D(9SSJc;zKWjh;Q}50aK<?)`U|d3%u1|gz68&ekdsdZGD1^2tfw{73DF6;EEWy3!h-FWenFie8oNnNIIEX66TL7l|wcN3{WWQ-#;lN#TBvsu|Wy>6k>tYP#4T}wHw<aic2o4!g9hulJo&2c28<ut`z9gM2ijwgb0S!Iv5RbG7YeOwzo(?iUbDY;MP}Qd<pa8c6iy|Fo@wfV#|zcF1aHtOjgg!FbNE7PmH%Bbqh_;$!VhUPop6<vDEyiV(^Ld5Sf$h$KOl`U3V4@EkA<rp#l}G8A8__@L_bf8XA%$GZCtaeN0$Iawr4QhxZMC>9VV5tf?W5v^ik0tgy(s#H1(cI4z?bL1jp#IDLYVF+~FXFu0HDp*-p58T1_T7iz(+dQX=PO$~D6<wf`sB(}f&wcA<|y`=~MjNb}!&N4Hm+(=F?5gn1CyA@j@?zbGL93d$}yRAiy*w3213$Y8QQi_~M=bnGw;AO7NWu5{-WB~IDF^nl$Uli18oHT-d)mg*8kS7s8DmS8yx|^dLm3GuWIF+40n8k~V!usJsSRCt`0u$A9C763b6Q4fq9wczrQq_RuM;xW<HsW7c5ya{uyw&&~$JWn=#_q7ynUq!iQAXTWhovevz+xy4H8g%@s1mABMB2Sfx7IEr3J+SfaLo?EawP-dNGFgGb0$(Ct`#ItcU#SHGPpsgl!T9=U`!vsHQt#+mBvs>Bd{=w4gdrl)RUue^fM1<)^RNO32+zJsXO?c1_euV@Suyvm(C$6Q&g|4@}f+D+?OU4KpUsZ%@X!ip#ak=_&Kn@sWI{szs<0w7$}#Phd++#Q-Y7X>U%oh>9!iHwT@~3Jc(CWE~ii#a-BIS{uF;i<}I=sDBYDBod&XAuJr&?O=w&w2$$+jc{7#{n4Y0*n4ienc*#cvA(yCdCqe~4M)KVB$+_7RN1rSG`o$B!m^*Qj{W6%Hwmf|l@T!F9NEgIc@vt^Wb`2M01Kg42hPI4qO9Vd*)5;&8t@YU6_Keu4FLheI7TG<y6=?-Uc0gmnaKjjfR00cnsoQI{voyqrniUccTr72JzY{MON<)}Od;^|`li0*@aV1NwfymmaVG%MFgD9=RwMMy(neg=NuZ0NpvY2y?Sil|9tF5CT4cnMD+^3R-bKjWdni==ZIO;gWBeT5j?z9?hN6X1+9W!e9qnRbEHtJXy$phT${@%{ui#-`sxL)tuvA%jxCs*d@>y^4#6ocZPX?2b@jqQ>(4w57eJ@tY?UNd$$BYA+(-1WgFhChD)90UnLWIAWsF{173yV6rc!I>Dk|JA$0uP%f06!7!@`tSSinbGHFuW-I0qFj&7p(ps`cv~mx(y0b|V{7=)XC_v;t}~t*Lh8e6C1gJy%LdNHSDP}lba(LSjx69I?|~Eq04M<n`l}!FsBNTF-ZyG*pletWiX@XrU3u}Pmyf+L`@9JSXl%o!9A?SW_WKpr@s{;%5rplul#Kg%Id}6I4f@_&s;2a1oi<@igRxSX?0RC0=cbR$_lLXZ!sM6?%75X-r{|t89XtN3+2@ZvZCE|Zbs?IaSZTs0#3MfI#L)r-<RAAqP!%xExdSI^-L|0c8t|#E1QA7=R-}<6ONjD<Sl6BZ@R1=C1-L!I_s?{GIdlK>H*ncafb78Z$dYx7h73G3l3n0`Bivc=pU7A={V|fPhp9i(&LA*{o({tw#@qYYbcQi`25<j<@CgMie{v-=*m+xQmy5&S1Fc^kT>JQk@%8?qR%;_VL90_=fUIxUscKaYH6~$|(vZs4YNlCR%W#r<uU;YNuIQQt=99zlU0H-f5b!q8!2a1=f|D{uW6lonq;~)nNP214I*>4DG@qqTxX2OieI>e$?~Vd94m*&L5Q1Xs^JhwW$+agqIvo*7^NZ5F)g0$U23E|XB<H1yf67at(!DN3IP)twf%Ui5daJ>q9_)BLb*2O!%n_a~aPc8e$<e*w^i%Gs?l>1%WwF(*HDfb}pPF%zQ`A{2S(<4sa8k;}HlcRI1My5w4@x7P?EmrZ@RJLf^>*Q4onU7<hict;7$Pxzh$r2cZh$&@6T5ViQOtS{^a8SVaVnm%7ZCM!xC+ZR+U05DtuSh_2L;#$GtQ7vg)M30kdr5yP*SqM6Gl~Xs4m51<sN)*NY-^oH2E!@RjMZ=edOdHrX`S4EM#%5J~^Y2O^szVs+lE+BH@zdD5xlLnA)yI2%}q;P<^9X9_34nW-KuQh)qZC``%|lb4q8Y^;$I7HNjk`@&d$MCJl4w>~hzs&@857U?`v3SXbfUF|J9gQYdzlBA}l%+;l#YOz|(0FOkFJ*=;Dq*9wF?PhdQ<{QR&T6Go`-#3^;W%0zZPqu9j)*`c`mG+A^BZCjMAAVxvg)OhGRUqrjw2(wquwROpg4+y{&_2{Uf*>n-kJPTwO>iRZDN5{&j>nI*n+e*JU=aXPrsA6e~Qm#OB&FCZs-2z4*+8F?t04-BAA9{#Z>)7#^e))3g*<T)edM+;D-B^EBX1+mW>^nQdtD8Y|&_PvX#RmL6LNodN91DFQ3G*~@Y1xaH9Y7;alG^^a`+K`62CE=jCk$6I1nK*uZ11!C+f*~|J+rnw=v~+LK%oB=5rLtQhz{okuwjku&JIp%QA1r?=3p4{Obou-5IPxWv59{!3;9pX#5WhOW%l3Q6t9K%U%i?6=He$x=KW$9;4l>!i#;uak9R?XD;PgOI*j?6BC4C`HdUF?EN6mzbMY_9nMG_%7OLO7C}vljlX50NHr2m#m&{)y(a@&|F}0DA3OY>n=et2TojK@n(TJgcl<0&^Q$K$lxfVuxqJDg54`DTLYz+T=md65LKHRy#135sO_rJU)(_EgeHEO+@c<VP8|0N@nL@A4N@Tco;+f*wEnqq8x2_lN`d*d8VDt2#h0THDKuWt`-LR2=U)JUSygr}F>nylfCv%_l_alm)30hX;;d}DX;O$^RYBjc=kB5vsV@Y)7x>x68Lv;V;cFm_FG*anq4v?)IFWf~Gr_3SMCs$fYICGv18uASA2s4+$>ndzYY3P$xmhp21L3!M#U=(q+}DXc~?JF6Y`fS0hhgWyH9IX*;V#@}e)`gic~(z%RpM-Jb=HN1R{N(mk`DPR`|du0<#+zVy%&dtFmg1XLL5z8TKmj6-ks((3;H3Eq^SZjyX6Ybu>RRLIr_jU*G{Hq?@yZ8U+1``-U&0<zMuJPwLX(1_Hl-bR;EPFfn>;IbpQb*~A33dlZ2LaGu>S$<0F@N(<AdxB%2|Z>Be_~dP5Tm!NM^I2$)+)L~WEvtPRnsh{4{Kg1+Dme4Bt{di`4hy;fC&~ncX07t30*>)NiKjc89n%;=-208i_rpA10mvE*@G*}d^B|VQ6@Cz(o`eXn{+ZS@m64Fsb|Z3Z%wljn9CHhq((#;_8El5<k{i|mP9s}82<Uf;3}aI-{1LD*0T>yRNzqM@-EhdT+kutMI8?USiA^-Yr+J{3>`R`>9Np3y2XotvZ}D%ORae~keI_zytuo078pn9-6#@7@Bk_wG=*B8uE$pN3__aHGlm4p-=&|(Q%uH^jn&I=JUQxPfkGC<1q22*LQ}DImSq6XxKLo#Cn!!8Anr!blb&3d?V`?3F~fm4oXHmz1lchXICyC_x3mg4u?7eZy5(al&L>ZrR9v7R#Zudm&>92Y_36PYV;VfoD+g^Pk@2y7W8yqkkhT&m3agDJq+XQyv59^%ID<NGs3NMUpdqbhrEe2{U}rcYdr1J<IG!OD$@8=)?7-iPm?se9rZA(sf!Y{d4n1hb{y`v_fjkXY(E^S*sX@R^V5KO+5l+_MNQpj5KEjRBMI$9Z(1nWqCa7&w2#24U@0F|7lF9qXESX)49R6n~hje>qFn)l{ce4#??0u#s{_|290(+Xz)Ef<aRP2?t=}M;t#g4K0tOFyiwg)GlkKo06Sb*=$A%6|X-JnpGobmE(AoNDToTB-Kqpe1(69-Qpo%`7{KMlf2(Z%Td=N^CN(YaZ;AN^Nj?tbQ(XAVF0v%t_vE&jSjE;)*Rnwl~8Gv@S(pW$C|V}+`XPtS|VjA2Hzr&<jL*5zNs`{U7lIRgI+`2Mn7pja(ccCpo|zbYCpH{zgD1B+=82_?H%ub5ZXI^}i=BMWVmSLiK;aaDzG*zBUV=Lzl-N8Vb!+FOi&hI>iv(3wZ|qU%XIA}2{Kt~En)ayrpW=$#jv*Lhm>OnYMLJ23Ssj1p&#c5f?L3;qX~Q}{EA#rwk?^!g*+%LuN~F}@72Ob-w#>n9QcnbzHkf$~<Kp6}FZuhvTKa#Nf(!Ba=bTePrJuhvFx^O6vz2e0o!z7yOlw=o=|{|e<ZqF}gr9ZEA66Z{}yB*<A!ppXOXKn4g1-o!n?`{Wyw1RKl-l0J_dPQU9Zb=S<1!*1v3DNk)ICr%H8j|e<Jmr6i3X&AKAYqgcbrM6t_EYzBnGo@~MwdV1*$dDyha%HU&H2WJ{P+Cqq3a?<16w*VKVsc}P+`Xtpyna*YlBhhte{1m1w=(;0?+R6hl$V=>k4UON54J*~KTCBJ9E@M19!v^09Dzzk1^FsH9nBOU)7&;xSi;Eu&7%J%1Sg~A81^}HvR$|>9Ou&E^ayIuZ=y_A=4v%#+hHwUWD6h^2{woS2r7do4!fM7)zsjbFc&%VSbxwQE0nFF95h$XP+z5Wu&8C*X%OYIh7j7xWjlZw+5ybar)OU|DOgaGid}XJj|x#+{PGwiWOsYz<#znE-~r%4pKi9+vdA~*!GxF%e*DUhmw#L>{rI^bzwqOe#=$?|0_=8_lEksLn4O!3Af(dM$4-PGPApC@w!k0%FjPnxT)dzW5RtG;p!2<PmWVFE2LvZuZVMKM#&P&utz+c%2!I6Y!}RhJ+}bX8#D473Hmsc%#8zr8@evFqRbsmP;rYOPcZoL+){7~v<7D)wPdB=!?OGFS@vmilmN1Xv5ydTu&(pnnuThib2&ttYZ!Eh6Wrz@rA(GXHWO;kwqgbGqubjW^%D(!{g)%FKK;@i7;Nf!_y5!->28kJp?v3F!mv(I?!^L&TPJ~Ruj-H7MfzW{gsD!y%A@|r}q1>bc-xLC{(_Puh49?%Y{{>8xEY5=*3rxvilf3`cmf%kjZo!5$qP@SvC49gr`PuONwR^XPzAbLw|KMHA*lJ?kT=p6V&G;G`BTmK_XnOS+FWEZ51|%@!pdH9UvV<BpVp$R*u%fGJJQ09E0UH5jebmO_f*XaZd5^Df7iu_W^Z=#ii_?aJLF7@RbL}KNTCG`b^v)y?A6(sOb{Rml3Ji}(!3xb8UVVc@iU6=oj2n=~Y3(rbiRRffXkr<^!Bv_tG})nPHbG#tRrTSdfXFSH^&DAQ>q%_t!cA>#0an7(Rx&3GF(fCSv4?z%lPP!Mn#s3>rhckiS(-+Wyps4a3yTeV1B$=)&a`V;aWR}O5lm4DqJqVRzUDy+u8$B*iW#eX6<OIfbaa;!Oq7%1!-d=<Vk>&!`}q8-ck4|t_GSe;6uo$o1D$Q|QEoI~IPrt>`8){!`k+Xh!3hQ--!uV>*Uh3TAfHScF7Pb)&WmofsMiL@?5>d72Xck3nb^IF-IC;~V)dZY_Nqx{0l$ovQ@rG7FDQgNHO}OWITS0UX%A*>ViDFyvYu%faoS99%%~~B0C(|;vnssr8h+p$UHDe24n1nuOlJn~zB~NG_5HKA0AiUdgz}k0hmjXRZB&sJgGqlE8l<f<Q5@GpY6)eu7`?HZO?#JJQ$-e0AzP`hAQ6>O@$C{`ob<ZKbna2NWKca=vdj>BJ%=(@E8C7t9V8_}!O=-%>I@|YSdW9=L2|ntwcx)UvTJ6vsdl_M&JGWPh)kMGin7geG|Y2zb1z5q`MJ5-r{_+b45O^^ll4n7fC$><0k543ib-CYwCTYkNp5DyhTIkx0MrU|qJ*>|lRBzB_Rc4lT7Gbegq$~JCBx1jB-r7HpPHm#^s-<#CbWqYFFt!>_Jz{%*%#)-975zRl#;x90WrO1fBEurFP;DpNBUGc`rPdC<8#kLLbA9SxzRO}Z_WnM2)*dgkCzYqxSIL#bGaYC5QJfIsvwvhiQ7=$WxXdD_GvB=7h$N&)5lI8eSY@X3v(v`C9-HqhMsvd%_49sPtRy`$BfoVJyu*3x!BMNm>y#Z`DY*`D-h(!ixd_?=3P)U)E#ciUMd5;m|~wS0Atk14TY)B!C*mPz|wKMMgRP)L1jvxg)=y+=H_RIQ*L=y-SYTjdSCZi%k>JKc54w9<%C0YrEMaEnTPNX5)}RTv^Zbh6|%9^cV53Gb^=$UfFihm5y#`_+k;PjAOx&ue|hXsy;-fn!iWPVBRMxX7CIC%L^V;w>SQpuzB`?nYcABAwM<0_72?-UEz=bTRk=}rwT4J9;AWwmn2~^392FcTfUzpA_8E<uRcpidhfFBaPK|DaWogt;$$LRu{aymJ8Az)o&I+SO_6k6m7)a8zZrq4iw45vn^2H{4@IT%KbAbxoz=T_d`{eM+bK6<QKcl<@gmK;4xW99W3q4?57l%OZ?F_GPXbp$@V;SIhLcawxWjYR|i$)2Cci(L^GQNS@!c;S=K5G2#FE8o<Q#$6m*i-U2zo@Qiq)I=?hS}Age*}vuDU4V-8fO~)$vx$9C>GKNSj3v$48ytTA`46opV^Bl6h3+M#b3>xD7_&5TYC1yi@$s+CF^`4Lcl3c=&PCw-Qk5$4y$L6WC8l$G<hH0Cu=~<P+>;hU9H#Fl6zwOX2`75&qB_p3pw5t{XTAxzuc93Mcqi>`_maAh7Z2lP<!dd1#$Re?Hv4i4)^)s+AY+z-mxk%_sT0!KI%Vv&-~v<@-$Hil6R}Cf6t^YhF0#0SIk9$LGv6pd=e{ADB|WG_KMRhZ79%^Wt86Ka=jU^_k^kopGw5Tk-Wtn=F3vJyUJTLw}5C5iN$V#x}YA2;DyqKFLb0cuhz2NX1U#6Y{{%1IFPzA99<>(i@qgaCEW=nr*8Hqcylx-ghHxZX~A<7Ijj2e{XAiB8JRXzDWhJ)Uj^-!#J45<QlYYB#XRK`s8&+JlO71+cp<99qp^xztLLP-_gJXjaLN3izKIsU_2%$5$?G&N)`piVOB<AGx-tbEj=<9l{}2v{_=Fi*fH#mkO!y?_GpMc1zH+jkj47Igp{b}J>Oip&(Axocc9Cfja)IzGt{Z%?=?#BJTq|lMw8)6+oyudTQ5U^I{O4>HlZZMIwi;^6E_5_DIFlPpasxD4U{!H8_~!Dv0U-`Z@)U{^f@x3}sUQm(n!dUGUJy>r2buLw;UL`!FgFhiUI6#@r`GXq!-6{@ziU-0EA9Ho$h&WkKI5a2-uFZv@&O_AXIFhdG&-S(yB;R`1=5BBsKJUD^qD6e5y;HkG<pC!7!(UuZksO|O-`+Wvia>G;5xM$!l@^!Gy>_FwjytArJ=w|9*ndeXN`>!!AtNzhm5NZUzev7oC~UkG9X1aWn|xXz>yNO&wP<xn&?f3L#HrP%vo;%7;wB0zP3&>z+to6CYm<nlLfocBIlEZfcZ%!I3ZF{_F!Bs6jcLd!U`xU{7aogY3j>ZiB0mQg~Z{Orz&z3-$O*D&pK6#C8<a$q?Q-v=3YK_{Mpjc7oVOx`PzE$O3<hMP$+)aGXsI8{O`{bVj{=`Mg_-&7a1iT9AVPp=nVmeUFI`7t~9H00T2u|gqVq4m}b%S1qmn77hUK@Rj~#pKz=JGdPR_hVrOFacp{`giPyr!bh0#N7VV--cA<E}-Zv}WaA^X<WP)@z!Bu393&BKtM*=E<30L_bb8317Y>AmB+>vZ2_-%FS{|O>|gwe1VJqHrRN8JV+IF5A%AA*T#;c6pvKCv7!)ES`mQBWubVd%^yN|ci2;%NinR=V{Fqhex$5W_WzDxF#tic{%hn5uZi_+R==VOR6O9(yIclBHjvWe25)WD64G1JYE4DjS9ok$C_X+rS2`#ML(Ax_h}S2GZ0K;HC$2gs<u$UU3MGDT#Y2N81Wwl4VLO2Xvch!4Q9moIxuZV4XzfEZH&S#HK5g_=0|<VAjQ(SNS{>^I3_OLQbU>C!$k5$2i>J1q%ytyg*r%72X+clr#Les$Nz?!~P^Mgc~39WqtI8)nX8}7;qzyNyK9-Uh16~N`dXeYZ;?DqrO22bR_&i;P`rPrQHC`5+es1$VBBn_W_idHmZ<z;E~lZHi<RuL9;jPlH{U3p>?*S;RN*50yTw40Uojae0fy}PgsK8C|>mKP)mJvs^KpQU5c`DoCV0o$bc}NnsGRwDu|kLUi5ULx+Um)p}(YjW#9y0=B@$?P-kR1Sb!=IlbY+V`;6K~&+fFEZN@H;GLKvOH8DtBE$^_t3-p0WA7I^Jri#nMaK~ztl({Zd{+`ku#G-~H)P@nj2=F9_>;h$AVv;|pXllkA7fNQ1a<c^IjJKSG_${q^HFDvcYlaXy-b$m!4Qispbr=m0$bDl}z#j?{@WFN`lSn$6ue6`10r0_t<KgzwHa@@J!rVi7s(dCK1-$1C?NeJ}0<=Mv%+ldq710!uJV*x!3mO%@#hD24qee{x#7&b{aI^EqbGV%mVaywI?7q}-9^-{xzu21KYPzdAXYgwC2~E}<yTVz<AX7Kr5wnvyEt9h!O%PIh=Ye9~CG(5Xd$3&+(Shid<xv`|MlxE#PGnm!a_80;*cnk$2SKgdch-FYqRc7Z5o8MEP9-|@A%3ob`(2v%CX)EXfo1b+?6CpzBB5}(hI6^`L@c_)$95!TL_O153*r$j0FO+>{g?tKzLM@(Y3kG5WNh#slL*Da$lOPJo&4u}H&XM35%BP=y3=?kt#TZ2-fuAFSzMzR$THaJ^xU!MpFTQ!Vy<-Z`4?YKaXG0l_^#)rS^E;Bsfb-VMRSF!F*IP`r{Hs^tU3h2_h22vgc@zG0$Fo%Tb8V7Z0cjG<sV@5*jaHiV>CNQzY-s_35F3)bRs$HSDcsv*f9dUt5@!bVUa5Vy(#RIPI0ZM6?{MhrA}>OrBUuUr59ym6FVoEGk<HJoqXX)mjnELTekyu@VmMmXv#45cqHi5x|}d_j|DlyiEU(K8vedWrLN>`&!8uLn3${Rg#W~+_-tI)0^%HLgPLHw(tOrG7`ZOT$bPd7N*(Emlz$Ui=;04_bCo`Q8W;XF#q*_Cv{qW+q@}G3yjd}L?6jGMP31Cd$Gkpk2^ET<e9f|_xbfmb7U~Ol+@FzizGc=I`^;VW&|Wmoxk^gv`ytAG4=rD)Dg>h0fWq}6qV~CCL5mUtE!wbIcvBE2Y@jC3v5ZX!By1vOMa$*WZr$@pvXMgeCri<)1w+QY=Q~u#ixH6l{x_n&i(Pf9)oNrD-3{pmVt!J<<lPq+9-yD3)!_pkP_pr0Wb6HKaxP1=OQmhO-iqW3coCiMG#0B23zu?1-x^BmLY`=~I@Nj;f)RVI5?NRbn0}-ga-(x2Hj0<Dt;Gq*uHa!NTI>-C+>?OcL)XIz3(C;(O89!I1r04@j5LykkrvhrTB5!xXgj;<f)+20+(-H`;s$i9p$*rC{Xv@|dGsr-<@So0bbU#jwUO4r!BnZ;I1Wy)x=n{MD58}gB4_FCuaP@z7${*~3nNnumcbOOl7Xx`Vvz2NBk$N>lj&yqck*b6H}S~rccsfVktNrdUq-#n*s;z<!F8}CIst>gCkUjcD(US`t&27N<WKSnIIzjdK>tLpKd>87of))1MLN(!eTsCvhx!yz*a!YM(oSgTwEPxEdX?0t$g)_PUm~}hB?1qZgn(7A)M6``M@;nb7hgVhbS?l9SSBK{j}^S1+JGA2s7hQ3RJl2Sas0(!A6FQH6bBb37v(2E!4W~N!K~yW##UFC@H8U1M_KjVptdlS>D}ZJ!X1`XbT4L>{2Gzr&_KsUy;5(N#R;euPFe3kv6Dvg7%T%UKC)cesZGzXG#V(YWrM=(q2CnOXQD@hx{tM2fEfxQ5U8ZHDz+e^2~c4#!UfcVO*Zi05<&RgEB9{yhV#OQS1)R;a11xzK0COz2N9^^pW)RDnVEll<o@0UL?M49@stt;sfl(YNzD)^T%v1gs&uXh-K0EV^r<HeA|UtC!Dwd0LQ{QhYf>Q&8mBZl_`zR)KRACA%^_5JiX`#-J1#yMzy*DIf%6k2Ufs>R!)qG~H_aLES~pf~+))}J7zH*QtdohFq0Ws-a5X>_I)JT6U#Eq%L9jApv_tA6vz@-@5x$3<E}ps3btHwjji6*m95^?CzP9H~5d<E8v@1ynvOzbm?Z0sa(}oe4Ffm08ZWJk;9W8(qc*oFY!Hpw!B^~d}<u-%@Sz8E%uo=u9py7!<r&{Lqz_@;>qF}*_9C{RlD+NR(gUsW@hV9SN<glG7<6Se+($u4ot;CuA5WmW)Ry2ue4Y*Gg91-aGp51RPxJ5@LDhtUPkK7xwjhw3F>7;?Dwh(&q)M+sx@doeIIqOz*o)LlN(7OEw+ZsqjUK3Jq7i4Otc5KZc_@rV^cQ}+D$4D?p<JJvFY%-_cst6WIIZPefOt2Km1S;QZq}u7>A#PmGqQUd2(V``uiI<C0L&kKRc=6Yz7iLfV;$)narlp8KWYi)k7!kqTIUowgAP73@(6Ma<SktpmM}blVa>o9(8W!t?2$wtCCJx{G=NO4nb_Ww6-g|3sV@o38+0c^WH_QjWc21lNSkmD99qZUI1FTiNNs=F>RK?7LaN<1jsQ(djmf=Ox4@?Ov#@y+15r2U<z`cnz;aP_aAo*-Ji#`l>U`Nv8EaT-8OMx8GOkbBVZQWd^zz|qjVwpk#$Kx$xfhkwW5->zWun?iPu)vSg)6>O1?Ja9z;XM0Il=;o9`2SPiY<z;4oQ$0-j_S8R0NmK&`?q8!{-{+&<VpWpjyUL)uYfeZ&Y2P$+a$n&kn3i~oOm)aYAmHF2d{5;v>GG^bzf`N*635{IXGq03GzD-2e0s{wSpyuz`vLmG71XRg<=BEW*G*gR@kt-FySvtqkvfUa9kx=7W@39i-#ytIdlz+!p2R(i|m_Mta?H44V^mJ2A5dU-9qwnyM+#F(<+W{ii6(-Y>j5>3#RM}fE+f)HnMCLtpIJ-FRKye>+*Yv-ci#wtx2b?fSc18aB~_B1@07)lOZ9@2t68x)X%9MLRij_wS8$D0e7$LB1{C!ERLiiSCxB9Z{gLK3}3?7k+4EWhuk9(dQWrJNcu{1ZQk8E?2#Y%ukc8Okb~3~PkC|5(9e0o6dQm!lLi1q?D6`tLK#y;DLIu2u;mCkm%7xWVgI#tvB>?r+Bz|i54rGb^H4;_+24*J>z?t}{<cNhN%t;DU!GIk$Od*HawOo2mIE<f2d*D_)O|2C<iIgvpxJv%B$QlAmK+};FG>N>nZ_q*cD-Qkl8*62fl3GI?0c6XiTP$sVZ42F_~w?4*TeA~9_omh(rNze9DP0p`KxvI%BSe`B>lbqYR#gu)N@oHpTEi6|3b(kyQ)g_mQ*$D(@vbP@>YWHe)s-=+?C+c5|fxKUJO1zx4*r|Y98u+r0h^rFl`oIFCid*whOQM<kkZpgLynMzNft?1fg~t;_Ho|uhh0QbpqmwY9(dI;j6@r9)}SSXQL{W4DLdX|1F50ifKnqUL7^&-A1~A>{M+2{y?hm4=+vf6v%UydpcTb%z1QeIYg{|E_c10&B=EbKOuJ3Q?th<7DQYKgyao}n1T}<eE#n6@}>t@jOsyMz7|LfZHyv94G~|f%}rLJQl(|$O(w=?j8`08(|R;CpaG0t1MZxay>E^a8!g!Fm^}tIS;90q<~3RVSBv8=o+96n%d9hQcVvs!@B^v8kzgBPB!ugJAA!SZGEt1bbZPk2C4@+%cnQ$5D32kFS>uB1YW#CV8T;$+@7?BXZbaC>vlkM672dB+Ea$HeuU%#?WuVhg<p;<j51KM8h5Ezt3v#?$UpYJ}fw3q9;dBUGXhw)giN>Ed{GSuOgB1f6D@zI2PDJluyh=ANn1MS*PvlNvOu&vEua2<~&@$eIudsm}#{?FR!etaP?P&$cC<WUiDA+zyj8Mk)0YAgmIeGNOm*z?@&A$Bd+==6HN2rZhdgC>&TJjG>KCcyK4n0z&xuDO7ep^K|aTxF(YL|svR#Fj!RCAtJQO@XTCH^Z9G^7kb9A7plM1Q}#l`jV5Z5I#A06Um^^<>d%FyL-70z2NxSr9l3;9GbH-@xw5)B63?5|@Q5S4AJ)-@JzM#MDKnL&bzqd7x)SQ=(O$wU{^n)S)nkka;-s2$xM4pAH>y%GB8AaEZZse+TvR;ahk2FJ2Cnk(~8n?1;hW$jf2zX0gXTwHip`+svr^damoholz_zrz9Rc2PAXC^ms_h5?w<+b$v6+=wU+@(JwAQJq~fZ;xc1S2_92H!Vt$^uAXn}P#{yZndJN*vkT*bi4x6+d;;V9al3RMMtmVzD(rU^>Xlk>JoIHFf0rO)E7nA!Msak>_`=;V4(V|w?iU0u<SnrJ*qD1WBNPJ>bRexG7$w7M6|y~Ll2S$uT1p~3iSVPFNG#r82=LZ`!%R8Om>X47o2OeToeS^mNYv<B+Z!N`olqqX{QbaVk;aLO$?`%3FT<2JV`>t|;zA7XE|^b7LL7Ou)`VABLko-fg@RVsX#fbk1=nd%uf^sNIhvv=&d0RDNtRkn8JE>D?1&y1^xQWhd}G0UCOITE3K|u4Lx(6(*!9S95%iptP1r;T$qC9fm`JfgY8D@4&M}en&!e6=MIFdWxCDX(A00pcxiKf!$W;9aH7z)NPgOwduN6(?7SGUa@v`uB8oQh$nP?^-!ft?Afa8~OYBBecmep*B=1_-vV7FY^Vj-6`mL*zHR9MK(&{w^Jwvd7CNqaXwPeH)+S;AACDN&-H2i3dQ?U@p%D?OQkYcUCT5VS@VWAa~dH7DOw5MQ7wikyD<I%9gEpd<*q*(N}9U^=1=?wc~@#7r<{r4ClQ(a#0Nuz*|X8WN)HkdFM49vPfpnkw37R(amw-fbOESM9I2S^8viB0a$^u~kc|H>?JtQ7R`-P*+>CPfNo}NVY6Cz-fp+$8u(31><{H8Z~~ej!eMy<833Uvxc>2u$?#?YQcnL4yl?rj*qOg-jJliWzPUv8AXqKw@KcRA_)Kk!L1~~?Eh&4Em?@y6Ph9j)n1_9`n=gFX8`6ZOE^$ToHR3O`z0mIHvGzlVb~*EH4VzB-;HWDWsQyL)QUq~fb1|5G@^E-4_uH-jHEz0cHg$MY}YR18Ea!NnxsrS%uAjQ^b-IL&<+<jcWrtyNQG;YVU2U1#Vo6~j;0_s5o-vcl&uNW`GTyb{(vH>nIr~j=XTOqN8Rtrs=ksDQ4$N&WM^n<4xe}w7LG!dXNs<Sg}az_h8?BpMP4hN5n(t=L<DpNZ>klDt2i547VDr|N^k~`6kP#sLIIYi9GjNsORcARWrX$FltRH{@>mRf<PwadCQDf(+6rN(V$-M=-MBjZYMX4u1j9^sArv3!PZJq{NAqRUG_(#A%|wSB2ZC*pJd)z*{O*K8ae<=<BpFP^z3>qmcL<+MzKmpoCh0HgK4h&2WJrvqd%**_WCvpV5O>ahze8vw*D5IcjXRT?(-u9vGXV%Nf_F-;=s_m{)08IN;m+Rh{acbsNyW}(X8!SK;JtV_^V55`;Zv0P`MujShqL=1TpDa`gp&3s-A)?kFv{AfWQV`@Ly7%mRuIIW(6s#o$eayG@P=?6|2<FAEuEDn`n(Z#!4UTFZhDCwr?$f2pp`g=&xJ!XMKL>5Gdbg1Tyf;N6<t5MP*IpS@SbvXin1G;-5m76$l5FS|8f0PA3~Mj#itIHpNx;NcUs9{GJcHqqi77QiQyEclBiQ3r@?AH*#O=HPs-&8Qe;l5%>?`BkTktfWE)A06mmdQX2IV#SC&sfq&sG-7_n@|OMqj*deg0Bc%#pd2PA%}Eg)h86^07d>9^bh15%CV-o`sD7Qp;lCIBEHFZgOJ1}7%?Mz%@~Zte-bd4F$X+9>h~hdAJ(3R1tm!TG3clz$YZzu~#<N3k}hv|fF&XEI!_`Dd`q8ExN54+&DgXJwQyyCMpeL!?R0JQ0iS07tfSN2t>7ROwM6<k<7j)#0rE$w2VdJLmMApwMVef|PDP+Z=vKb(`4Bd)_K{ySFp==n7P9!uv?(Jcr`;;O(u!wd<lmbGo3fwQ8)ZV6AnnfI)M|7CbYWu$cWcEFOs6Im|s?^ryZXkN!0B&26H<o8?ef-7rmZx#aJO4#A@4Y3vdMOv)m7kyla(-{pEooZj{Mp3YjJ(;~T`t4Ds88Sb8g>M~mwRPhnBZub4pclIyc6eRoQ{V#9jlx{;*jWKvqP59vM@ULHIpBcWt>tu}%zS`K|+)>28vmw^h5P6xXSdAL&yo&{?KVqqboJ$<}_YAwwt%|%^3VxQwQe^!JXl`5G`Ti~jN0XDBo(nl(@LB1TKlk5<S1-Ut3K$f$jd6r~R8m)U41<Z^dut?(l3e1A@Ak!u14I~^01;~+480!8eh`9=eFR-}w+z0`_Kr<rr?$3&*abh2W@e(9M?9&aM9N9Cb>c?b?uGY&U6v7g;HzYT7;Z#h2iA2XYb(hczRN(3?my1m&o3Akf9e|(>)TmlQ1f~~^GXDkQe;YQt88XLM&D3Mglcmkf<rUHgEb7LQnsMu1nS*teWBjV`Yiftfx44;79Njg9(CM`$%%;*RcWD>*8IHCk$mCtjFo2y$v>T<yJdsPsl_Euu)x#E0kN_KXUoLvLd*JBaYhF@{s5`ILb=#JOBd+_Up%)hBv!bHANb<yxAs5Wf{XZpE{gxso%8`N_L=um@+$O2^IA_JkS$UWGeY2VOhyKts(Bcc@TMCh<Uryo-4>Cv9^-%5XCHwLO6c}brhD+t^{}W<%+oc?f9`~aldi`KlXFPGU+r{TT%l-D91F$l(Qt(jNl3*DvH}N?p}7$H7xQQax|R(mY152C!kBXoOzlh%W$THaNk+(~=%fc?*(Y0*gCIPdMwPyZz7}~i8jd2f`gF>h=uim^FiCi_@1#89o1}CqCcME&ix`enYB$Qw@!@8c9tP*z%>5l1Bd@cAW&mmI%3j8kJq5vdSk{bh$KzDx(tvWO37KU98Fq%CVS^i6`)BWhiy5M{uR>9?H_%YJ^B?Bfo*izV6Z+wy$Dkz9{+nOY20X%zWFF1L&^d5Lf4Gx*gkw*pGSAIsX6Q?ZQ7u+q&{PZ3B-&%;aNscC<QrkwQXYBt{(tNdQv2rqhku+X5DqttbO4`(FEil!6$^t3Wp}AAsH7^l97l`9>xQEMo=K!R<vip~ciI#_t{oC4B!KOt0ecVTtbXudHFx)86k2MEpBWF%ee^q}5up^d!=$N2e8@BMV)CXV#!Vhf(_}>5w@31pF1CU_VHGz_-#v66OVp0G8JujuVpgD(5G2omcm}2sYsc5Lr!RyblD(`D7NrnI^F5W~1>YEu%Y{LDz*7YNx(U9X5Ei;N^^cIu;BQq-sho~(Ct5Ov7c0(r<}nW*s+g?R!ed2ch*TjGEJ&?_1?&Lj9vT-Pl^4^H$!LEx#EdQZAXKD<RJ1g8<R?q60X>d;#Z2Z$%yyRq1I&v1mO^pZ4{z+j>7G5zI#t9B4{v%*-{c!9ZMlZWuxail0-cA17P(=>3}G*$!(rNB)Ii*c4D-!ets3j59)a}6L->-!>%RrwuN)e@B&Lm?V`{Yz>MkUfHGrBUn)xF|BLGCD?>x}h?5qvgWc+H}UVH|4khn7Iz}NcO^<F;`pTWu(<}$&QN>$b8tv*_fW7N=>cd_c?m90Q7F!w+vvS9XF;t3hJ1?%HAsl#+FN#P>GsKuCD27UmJBIc4lI5>h~03cVH8S6jKES{zkfC1UbIoW1l?If#IvYdJJQJU=N<A*XQH50(oIsxL_(b&CW5ETQ#R|a+UB$h8H^^z<=)26L0v6w;w12<OFDfwSS=v@4bqOxJ01<RH;PW}xkB@7~RZ*b0aM6-<lwS`9<SH$Ee>vOc*jWeZ$D4EDwz-MLPq*ulnmn8=)-o^#Twlv4KSbw{rFrSP0MVOz*#U_KR#+-qiC3!nOpl3HIMvHpEF(7TSTY)wXhf{D5EuWLj%fyPm!_)@FoIz*ULAeTu|Dd`6KjDhnSqY;uoxMg&VuTN#i7W^3t+J81v#_hYS;?G#4`XBy8odp@S;`4qa-2|<LDN&0-M|lgA5OGORg;E-G-?aw${8n7$5EA}Z-8~T2S{%5r7{``F0vCaHEv*|wd+jFKnlj?wX^$Iw`{Ygw3BBCUu^7u02x%5hnLO`Km1fjlTb~A2e(3wF{-Ny@v&X{V644-CLzrx4CUjzARwTw)q9IsS!>=y$vA9@YCnm<J*hdNV(9@o0$4Fe;^5l)$eDO+U0<X{vb2^~>%<LWHKbPPpI6Z*wjTgoyFCrsr3AN)&IjTSXhVq~nWcQ_)#6kT8HX?-n$#H?dNOoedYp@~IYvCZrVp&N@SN1>u{>7LMva%yxKPsLVe6>p4%8|&7T&))$vBvPzFe(Z#$_`@Q%xth(~Z}gFBU5WuQr!m+>I7d?zztpW@dh>A)@_TJRDM|oSDRHs;XmCu*x2yUYQY0BMp?PY)Ffz(#MBB8w7sm0Ddb_f4Kc`_xH#O!^N@hurrX$-rH>%nUMg)gEpnjt7xEt$2SbO;o#y0gnOU@*lf%3`C_=T3q%p7a6P2v!UM2L)YuA!CqIo_{%0^iiHCzc`GCul|95dml!dzSdNADi8e)0+ufYn~24n<cFVUTp_?^aBB|w3Tm7cFOYUK`W%6y|XZv}BoV#Bh7cRjd6E{BF_-f^egkui%58cwX#oa9=E`D8#qXJkNt(@6wYZc#LodPX^4Xu9Fj7#^Qe6R5RRYmN@N;!%(fw9qp`JMmczxKhVP(KmvW04zD#MvxX0MuEZnQNM?OXNqA_@ksX-psJJCEym~w>X+$-s+j&PNn~c}E%?Lm9w0l(p{?gNJfsl=J7KbC8rV6ab)mQyOb`}ELDSs%2s$bc*J@S8N4xpCq*v;AX&JB>L@EwetSVKEPCYPW{b2^7K-+tkqYL)md+Xlq;rqKGyS#u`eRSD5Jm8?fy5%|qK;@TaC^`^q{5qYKf8rD`$`C^^7^By4$cS6Pqrq+jD_Sn=3%XQM3#vDUdthQNWn>U({=}K2h=)HpN6L?7A0D11xq;*iEOo5bJH3^%njb?mN?Ne%(&>&hGc4X`g>65;j->1~`F0~mMMjIKM>8T9^v2MpMUsEVsPV}*+xR{CK-u0j%9OozV*_B)6=Wj{!z&95wJsE{@@{IwH)w85lfthX+2Mn~L0p&E#McLZ{XJtnjUawT<xj7w`kzAZK-toah#%krTW-_Io%>#Z|2RZy6@Wnhgt*7dHP<OMW>JFCw8i9gxJV$u+C~Oh4*x0DCTxiWUh6Yda~w9xrQasC{X3SLa7$S*Kk2VCL+OLn+^Tej`BJtu6xtAb<VTr9-|L@f5Q689&*V5Wnp2e_&4*9A;d>W{=dXyJ`)8p7-Meju)rqGw^7s9%t>Klsn8VBs@dZ|f7?qNrzL^=k4*Afi3^7vW`|l2KY;tp1tm$&^cJGLtT*4dp`=1A3WEnB-&Gwnojp?;kXNe4^Lcb`B{Rt(d>QI_!xh>W>^R&47D|OX*7!fqO^46C+t)9@PlD8S}5Nx~&c!uhsr{$IBT8(P0lPPyICFdG5%#wPzRISz8f^yCXqHfGb%eCc}W|i`-=#6=Q_ug#`yV*P^^jJnw#fU;E{EiW^^3$ebsF#E`d*`NDA&7uw?pT^HS9-0^nauFb3&a1Pym#+z<GS(%|M#arl<ui2vjh<&^)Tqtj4a8qCw}RX<fa)67YGzcv`7F0fTS3PS+Y%glvufz5-Fl>TA@3NEvJ=kMwVr1#=dtg-*4hSMR2Y82(w@3RS%GIobJ2UusbrU>b%cB`|PvN-oK3wV1=El8+dv}Lt3B}#e3nv4O9L8r&h7Roe_!@;alHZPq5_{A{MW7V(LiX>w$`#9-0B<zQS(Ph`VvC24@cZtRKTfYZ<|J5;ILT>s$%q<t(epi^&Xby@{_}JEC#XajCu7pKrFL4b}_Id4Z)G8!}3z+*@(8DNZBg48ED3_MuGVz@e_6FZ!uMhdp59pL!}uB2bpfIXxX^P|8zJz4-ELubw?W{W8Wdji$W8gX^$D(L78nWZt+<#;Cvfx54l44}P}|v#R}CNa_W)T7kvLtU~s5wZ`wFURN2bGFt%xd1GVe&O_MtwVX<3uRxH59z}=;BvO+E4Ucp~0HkCqX982AmLpytY+W<x4ve74t%804vq2Jn<34o2hhI#c@ZbAT)+bjAimk|S{P4wBP9gNCb1|fjGu#q5x%~9>x#?G4#ZlY1jH5za4j7}x#6jN+Qdl`I1zJg|kjRvOf~P*GOh_?wfj0lA>P#sT-$qxSTL@cMT9&A`Lqa*>zaR=u=W0Q@9hg%)cazLb2!JhZE=X%FTxhnM3yTZUs3p7EmRfunq^<%G4CA-7Z!qcXe1dbn^U1F;L1-K5Zz$>cf~PWva)!bU%y;m63L^#f3z6yqf@woyy#<@q>)T|JF!+3P@b;C$v0(o|V*AvS5A#SAUjSuh!EpD+yc9LA6Xl8o99>FX;X7A#TvnNyhOm10BjlIp+QU<dz7dhJ7ohqOFwD<vdnpvH6Z}f`B9u@eww5|m!50X7)kDVOSOSp~jW;L_wtc9CHVeX;n?Os(RuUt7`d$fE=@|TP+>WoN%r$-(uOy5$LSw-Zl&yAa)US*Fv5<xrhcm<!BvT5t^Bt{m!(Hgi6Bt(~uK5>0hz|20YZ(&JUMnnNDNEa}8$kJGvkpRJ)3~d{+W6h(&PRU%R)!uZ+MM>*wZZydK?=JJ4AAz;#a39iU&x0oO{*QZf-lNEhh=+WGT`P9#qB0C0ma{9pfj;M24U~^C9w!Wu4xAg(~k-t4a5_S3=8kqAMQN3RM3Hr@LXcoP;p}lAo@X%ET<`b+0^gUS58&$R8vkouZ8i&Doi7sZM@z0e)IU@LtqBlmYT{h9Sgk@W0%3cf+c=%J>;J5ymNnW3oF^V`z1_VvdOcH%{mn9yTc}^Kyt6ZZYn$XE)(pt%sTFQ3NteFt&z4jQp<@%W`Lbh=sx87>s$cau)>}WqXJn2DKI%>bm}e^27mmLta9wnJ{Ea-gL0-+_VDMY2Au4E3Wo}2(BQ#veEY2=8A*O+C${&uQ7gvfal;d|q}xrM<Y{rTesKMlAYO1@i|{B{et#SaQO5Qpw*XBj%^;z4(-)|E^EOQX*I!^C=)X7r!oElZ7|N-_0_TTSPQ(J@(R<h78B)FZA&>@tr7|9WewUw$=;VYmK6tQ+=P!hpUf*;k7`jmj602X(Y=^FU1%WOLUOk$nE|}Uxvl-xq+YblpAIezxg0ZC+@vyu(%UY6^Q|Zg<hrLu48rbf}HK+((A!u28;gQfRV;J#Amj?H?kjC>?rrlB{Agfmjnwu27{F2qTcGQX_95~~C`-BSq&83fn#8T$oF$fq9q=S~MT-J)p6i#7YuqIjHJhYXZLj`%noH<dUip!yS2wB^&3tAefy+6MTLRGQgjEVr>!*Yd6@zdjbR|<HDV8=8A&4|l;@S8h3@4{*G>Zihs7~G6xdpbS_S;Q;8CdA_Q+`0@mw6`vk-`=_yF@^aq4uD4Tgyi<X$a^}Z*zZ9|d<R<o`6i?93n0Mm^)K;kLWd~$@Ob-%*~*+6bLigWN4KBLM(EeYCEnZ1fVl*S#2C6jZCbl;UWK`Xm%BGNKr||a>BCIkHkBA6d+)e^Nii@e8IkO-3~szNpe2yGXXOnqzaTe=-)*Z)4>glC<~*n7B~z}rQu51ymJEsP6itEZavG4m81m+J_t%e5lPwMyK)O=mhhL(Sq$stjlPeuE1bGL~GTR#%<Kdmea`f{kMhO7C;+?O)KE@>Wv8_$w40<Qb?w(DHG<OJWsz5oYF*0Vbf$ZG7GT6H6!&zzP*Lb=n27~$U1bPCI`V<wQZ!43B%%FjEb|#Aab_AJ6Syg-h1A1-C=Mw3}_SyaHwa>PLX4PBE*LF?ADN_MdoS-R|RLWjDUWJgTF0LU8c%~t>#<kSPno#0`dg&XMwB)Ra!tft?R85!vDxR>fZsdu+PUf;aC(A0kg_c#(NxAvyr&n!=^s?%H)+nu|xejucaj5j|&w;J;tCA}?kB7EMJx(mj`Ttx#lo+J`80}LT&WS#|Piol=p$v*D(v&vcp(XU@Wywl6NT>n*i@jKR%up${!9!^Uqry$khPJ_Tmk83L%2EtMh)z*oAyT_5>fVW{5aH7wQGL0&4FX=m#f@)w^H({SSo)<#aDboL8#+mjEYfqzqEnT+UVF5Kax1x+DQkQOn_Zw%@IAq_^VwBGdXdwfF@1v3`slvi@w3*rqi?Z*IHF-XCq6(28GIofNJ-Cu<7dc>z>s^I%F!N%6VWgXNi>WrxcWum3GT~m&XDX#p1hD;<ojR7*mip%!-_m{f&_$8I0ox;B0LQ8^U?5_7rJL*Ek(<+9YK`Sr~R>~TL&kCJi%Jllb#k!M9vLvS1kP0w@;J7*I)dT&yr{0gvz60Oo6|9$a-nmA1%>5Q!X*o@!@?Po@v8cCWL48*?r(^h0?G?uR~l=TtaXb=TRP5;7N|2QoN&4I!?$8O7|Ih7bK}8|4>sIBf@4t7p$|e&ZoRdi`tZtI>#6FvZi;gZiv^dt)N#Mby}SOW!+y#ziu?>X1EJtGB&4`+#)6*Q@H<@qm20V?cI0p4jyg+PyTTCy-lAb%mA;N=wu9I>JQ$z3&-PNaBpMh4_~IL(YBb>7{j{g5VJvXIv!lwhdc<gZpQ)h{|N}rra%9ufsW6FwI&%~R?I?>l&KGj1s0sE6(Uz%%+Bv_3sMhbKf7@NNf2cp;7_+h=F{sI*{AF;j2pBhdY8c;KhU%1WsL*>4Y?mu_Fa!I7hIu-J(n+8-u>jqY+1s7l)n);S1;*E2bKW`hc}waHb6~zrlzeNNi99ZOk=p1ml$PB(6ibfIy(~YHwMJaybOhpJIaiMCEBgNVr01&PS{MAJY=z;;NbWWUdv3Vbg(4Q=tT{4rgRwD0u8#P(@p%1-5d8&4ES`LL?z{%e@R^yr}%4zIs?f;_XOC8gzelcDA7jbvPVjMLk(HVyI&I*53sM7w!+cTFXX;4AgDo`N3qgOSu1Q5?5R>xAg&FwruXI*4))N_Hi+FHVqfWYwJeZ4r1khK9C$9F#?x9sWoyy9H(`<s*ZF_H47nU`p|Y7J<tywTju`jBrOb1b1E#qz^}l@;t0~+mCUpz2zvw59T7OuUe04u&ET>8+r;6IA?$8!(#*Ng4+QY+PLbJGsMn7BZR;agfj#jNqMl>j8L^Q}z5+*@#wVp6v74ZHYxia{|hT0T`w9*0~<rx?aIv6pV(@`ZYdCFd@>TVy)V2N(`_kR+nU%IDP{9{9H5j&s!YWLRVRH>SHGr}g{xT3g@wQH({iUwA=At1#ENxZxv{{AXff^tjv`=D9LExP#MnNZiAWOEo6H{UXmub*)-_<2{>5`H;weXSHCZhJX6KAstt6R)7hEO$wK9#28$HnZX`CG6gz3sb5D%X?k<SXOMGj=t-{(O2$A6J_#T?7L_)7M5*ovD=MX{poI8Yj^9t;rFe0BWp+X#u%X+>w{Z&l_i@pRa@7#ZgA+u@fX`P5S7T2_UkV^rY4VQaBCCw`ybzxc*|t}1S{(ioUE}*D({b9Dz&D*&h=eu2;Q#<U|ZkaQj75)oPhn`EC-V>P_8LY*fWSr?M3ZwvgeKPo(@IsTw`H`s2Oo!o7!A+zFw<#ftsc~{b0u~#y@C~<IRpS;a>=iTT=+X>M`0wF2D@)bHCc1MJH?!g;X!N;>c6L0%RtmKZIS0_o-SjU9Yb6D5fu#*J}5vCQek3`_<+=ebjKv@%)e*G>wxobWJ<Mx{r`?Lk1@mCRF?HhVTm`UeXT<c?rX$tymMm5~v)L8N*j(_c`a{g(zfkKDK)!p+uD{J34ESmz3MHZe$`765u`l6HM+&4HgLT6hnDYR0rp^8gl#qk09=Q!n#6jOa<?&OYJ6%PRgRnNmOeu#odfV*`t(HQGZLknZ4m=_6q}ue@pv|z>^0xgQ0jXrbF@2t0khoOfZ^!<dd8^CMXJot_cyUCPb_g_@{*bj8`fnOH)V6r3si(hLQ-U4S+?)OynpMhZ%RZB05jK5FDHc4jmd3M=*Q$r7ghTM86eG!v41I1Ykn;KCb@AhzgrKWlRv+7dr^uH>HZ%d8Y_dp10*n#5;Vd=wawK;fv@RkQXayza+{5lXWYzqCqE-xMcXB42^5wcw*U<JDb@?<L_a>vMdCyk$hw)S6Mt{U1Y$65wJ@JB3K&xt1_b6H8RB%GE2ED#HBCj)tqjcT4<SUZokSIMw6<2ms*%7AuR`UE@RTl`yTSj$WR`N{Tw!8IcM&4oQ!5FxTia^iCCN|zVh8~3rBKxh1Lq}3Mm9KvojE8K+XU!C5B2QdPuC{piz#eX(Is_o=I$%ZWyovi@U`&qUkw_Y(7Wpo1|Yz?(K2ageCeM=P2a(MvCb;Erd_X8MW7I&bF|HJ>5h+df3hE#c?Y-iN>j#d(kAtJiwg6Ow3HR7e~20pTyFpFipkw=<Q+$r>Tb#ejM?AlQ0a@_vb9h_{qRi)E0O2dCTz=W3OVv?tl38;X^z9ErJw2t<EvS4{Oa<ZGN#1hY3F6*_PCFDteOB(DF?5lXmyQOuK!-4<=b%vpiF**80t*n4gR4rp~sZ6&rhU)xokOtOomMyAMzrE<=S)K;JJMfdf?Nfyx@8rO6?akCr56nvzA#9OAx!mQh|X(jfn_)stsWpL+598VoHrf66-nY`55e4J>*d{_$rp@HCED*aJyBDoq3#?WF6jls{Ke`Dw0*3cJ_QSsC??x9+gMm;l=x4~?lz9}!fLR!IB*;PTEN?!pTdm(zA4BdxP|c>HcVsTT^0S)-Pr>PqxW4dmd%hlBrX-5OBkrewP6bWm=>-?>cz08~fPIxyT8A8nyg5M9_<MYtnF={8hIs!HaJ?EGdM;bYggMI%ibEm}>2KgJG(C35RB4icB-P6!)^X0u#}V<zsZmnjQlk?6)*@v;<M>4s&uc5w4PT{7M#)9he!3f5e;k1#%=hqUO0E-?nyy$sVW7bx46h4>B|Ye<1@H8-J@a87ocpweZwFVzb&nq#8{KQ*BrUJ1;4YIrABowluIFRzShQ_L?Xg(#mr3zsE#V9GVCa_Dor8+pg*&kLJ<I8E2A);Md#iZQvz*bKkR5QQsV1mb-Ly)7In<lhgLt#4Me1Rzp^*D=K*L8{_1FFNFImD0<->l=R=Y;AfYITx3{S8!}qT>F%)`&BaB{+73!g~2A;$^>4XkfEcOWG^ByN$_lKjU~P~nOJT%9)56uIRS*po+M*qlewv$)2W^rRqjr(1v-J_9X?~njnAZL5gno@QNfZ}lGxcLL~bQdOtQj$Q$zs@RHbANHqrA!(&}<a*2g?~B)Q_2dm#5&P|=zDsI0o@>CX!$AyspJK6(xKUEFOw55Ik{*Pd_Iy|6KRk`s@OPaHe^93_S|I@>}`W^_XR@|U~S4(l(e2E@H;)~fT7SBp_}^uoDzxA}8uhV@Qi4iy{SIR1G&-Kn<XUgSMD=H=a@3;CTG^KeRmo7jW_^6p&RoSo}O<D>4NsB-|_H75uF&lPxvNYNP#yqxW(=VKfgzZNLMJC@r(icxi3fJ93Z)DAel^~pDkE-aW9f|2pj(GdP8m`!vWn51G)prnFHR$Qy_Tu*?PB`c1UjFA=A^VI3rPMkge^66L3p9_AmN-{796`*iZ34L|2cRiwNv~#U--O%yce~4#Xuf5o<#rB;lx6_!0@-QSFs!qP};!CGao;Z7Y`utB{JAKYvw~}fL@go9r;Y#lmJz=j*gIQJG(~2%QpCA&0v0I%YYpKMIYk`eeljYVpt792oX762dLp+rV-&fN2y<_^9x&y9+u0d^is5Up{Sa$04`4ca`G=1`gS6@7N`rMi@&PLA;wcZLD^I0@~u1l!QkH+b+5A;O;N@LOr-H;UwVUioeBpeIMR{k#JPotA?(lR!f)zMMofLdPP`-j!^Vs8a&|1eh0`?88lS$a8AT03ACagj%}2f`zq!RDIvdff8#05RVQc_<7!r<@!W)D0R9E$1vsO_5+<gpAIGNdoL)2EcrKK1%l_QJBD_@H5h`&R$=NT=)ndu?`|?H|!C>Jr?JyrHDqCn^Qs1D&WsE^VQY`Ilaxbmr2q3a@^}xXBj~@jPcDmgrA7K<!ZMDYl%@$^blFb2-^6a0`19e(CfE5UZ$CV{81I>`B2PLj@F8Bgz~s{_0|&3(1yhvrL@1lZDd5@f2kO>CUAoD@{kdl4V<50%-6=s^q*DS3f4RpNb2=zMCzC}P#u1Ki3|9?IS`SEdTR>~VI*tHxt0Yt31z%<?K&ABN}#;Y?(c3q4B;GboeUZ2GBGF`nZ(wwVS60S+7s=WTJP4;fFY5=4)GCVFs=(?ncC}3QeG)U1-fx~;^H~yXqP7m2|83yM7`$uEJiX9y=JQi;)Xmh8nHa!h6n$tF813X)sW0lR_8jWEg`-N?UpK?iVN?#JY(Y|SUaYQB9a~Muqc6<L7JyK*#sH^A91E})l&HHp(vpu3OqTsFkvwNy-hL3NCM&;nKIRwzRzKtC-?Q3xzusAdV&s5U6$>f1%haGw!D`_ks~gwg(6#|%Xk8zV=c{cL;{F1WP<S9p>l>iY4mR>A?k*1+Zy_ME{395*fd($TK}T02Suxq-~Y-Avi|tqC3NOxWD$%HbbIGd8-*#~^4mwxr_HUP5(-x=4BmUF4X{7CwtM4K9a5H<D@Em5Y#AunU~(y1ohv_?+LbAo7G50J5d*}Z3t@i==Rn{WJbzN)(|$AEzTn^_3Xu{j=hR#!b-{ukRK_y5TF0=M3xS1G1-O>y*5K^#!%zhVw?*@Q_i|4N*a^$#gl5IRmKC65u7W*E-4J3A5qAX}NvB2viaw67)8XVZo6yoPhsXKYv*(w5*c*ewDl~KLm#f^cj0V!SeBi*EZI?$r_O=x&oM{pRWJP`lT5x6#2ZvE$@P|k`K+FhIk37Mvl!e4NIw7Rmr(4c!qzOuUoRq?GjLuPyqopbBt&$f?DGlXXS%m`DyiniXX5Z^3huh2WB>CyrU;LBf7h>Xu5AiZ_hFQ1Q=_k2}z;WbAkWZT#ftheTT&JVV3vJ4|7jYsWo(40o9jDn$LfMVbTVcxPbt15I#>Jq9W8nk`GfU696U2<qMy1iwGT%z64FTVKmB^nZ%#?tF1Tl&Pxx4)KHu;>`J}{&t{PhO#O>!F9{s0ehzq^e-w+dqlgf>T0>B2*izl#WN_8)=Yridruu9IUA@4Id~yYJpbhgchWa-DsC$$y8yJ#SsMty%XQh-<I*C1T`VVoxG*he`Sx34#c;D4VqNc8wIHpUaM8V7ShH?F3xx%q8RhkcnHJ91Lfcr2E>lA-jv*Cc4$lSSoz$o4sDtx8bd@y?nHWnp>yZ<D1qF-n?u9mnK~&f<()E2~z+ieeKzulx;xPB<GkDp(+yhfy_k?^MVP6Mz+eu=%!HY=^7;)#e0{%!r7@vhV$5H#p+~8GEw&C%Si+hl=c1Sak6t&TdxbyPBMPvDz;)Ro01%glBr17?zy~7%;3{i(ec!B@pFWCE;W>`S>Mc8lNaZmYJV<Q&z^*oQkS9V-trY5e-W?avvrYO#WyAu9$G_!+82#(tn}^whQI!u9J?@-HiOYn1hDPvJD09NT@3f(06z+=P*ZJRr>A#7zRhJWkM(C>FQ;#1hr$NBs)r{wC;-}w_Idu4gK;$9h8bK|RtPkCq{uJ;Yn0LvC{Uwg-^r-)TAoRdQsaOa9jL@>o?Ic*hU7TGS_3NAT(HraJF*Yy8ab(^Ibc=;-5pIiwN)myCy+U$)KboPbkkCq?6iALQhdOfrb%C$;hd|cl;Y^dXl~6OlHsx`wGRzEP>>-@#|3g|(58RB!=t*M_>295)x3fKv-(Kjh4$@{G=*A1?OCXd=vxA-VOZ^PKTG$+mZjw<q%-tyw-mAq%^pTXi>Br>?VPB2ibB)?JBWc&K-LONt@Ha7)cIp$10w!5H}4aOvA(I4GA&lA?gcTfEZRY>t~nw{Hx!+Tnd<%GD28KcGrtz$X0KR^k&Biw8fsUv_bX^65+A8i)L_BJC!=VMAW7R+if5J9hEHsK@tAu8pUf19Goz00EsIH)Ex=DKeU3sz24(&o@qaSoZMZv2w1>7sn$9X^XmmF@e(;e?gpX6ee=@ZGYTQ^=5ssn~bZxb}b|9P+%y=0)g&^Nl`(H(>m&QUBYC}x40%=W$9D-)+@52rCT$;==%##7POzqfqIBu2Q{%aWk%|`Ik0U5Ugz=lJ-;rCE9Ap<@B45b~YfRyt4Uy+Z!wv_N!4}^sSmKDGON*SyL`GN@vi@I!SDN}-(Kj%oBT9o@40GEiZ&|CIMl;NxwWu>Rcs#CKS;>-A(Xkr#<B5c{r!zeI`&(q9lHz+lSk($fJ7RULlJ6zFb*woIsoSUFZXg89y8lu~6wyN{<D`mV~o^SVJt#!tDe$%}5`{eDE&%GDWSQ{@a)Pf`J8og1%yu6v8pQbp4=|Cm+L6_rwm&I5H&DbtIzW3GFU$8L@IiJ0ENkG)lD->u8K@dqBsU5!mf>2lJvG(3Wg@sIu#WbpHpV1{axg2m)G1~E*yQw|fl#^`Mfqv_@eVTu$D|V#gVQAFa7zmE#-v)EwdQO!t#&vlgI1B`JCm;-8;t|i9KisECbD^)8AycTO*Np;QK3}^^e%kL-$E^5=NbpQlu&2WVq8uRUt9SU|X&*kMuY?3m@ZK5wdxmKj$CkHk{+RNWy={tpKC!E1Ao~bpq>C5kOLok7DUx~7Y`YDs*!rq^Efty|mR*bA(DL@JRi<LcbnVR}Fv*0<buzw0aG8~gq7q*uOQn4@OJ6l(FF3PS-y8dppt#t=JHDr<oYtALDL2C`+g-xO<0r>d3OP}f%P5gJBE^AF7z=B2csWTw`MQsO_NohUG^)by!Y|!t^+U@G@?VMMyPCSnaaif<Y`G<|KU!wgc(9$Z4p-L#b%n3`t>%c8_Iq45sQ?~p`-Bo{wrV-#h(qk|i-^hJib-6BY-vja{6hmVAY}Hd$%x*CgaK*t!-MT#KU1|_k)TL*0W>*dy~pqb@;*y=B)W(c{=X~>wHRiGhb@=9LzuJ{3TB2DRQ+BwQ%3sLQH!UbJ5!#De_V-Xo=Vr7;MA#c#L0qUgt25#mZA_2C<Swx-_9qS8a>$=^E14wo`K)tmF1+Kgw*1Y5v}^ruj#JI99S2E^vSsrq&F6u9oi#9_gp=44V3F0q<U(Ty;zs@gqvpaLI~iH&;4Mwv){6E%MqTncR6%nnF8;@LYP0`@;Am;df}Jh!&KLjo^_JFn1IleQd=%|%k~heqXCqV5xqXOA|<czV-H<^GIM3x8RG!%y+{+6sqr%JBG|xhe<&TURQXwbgj6buS~A&{e6<LA3dXgfR}mz|18(B|Q%)mn|0R`>#gOks?pF-C!ngVfI@M=6ogYUgp_-RjB2yCOm9;mg8a8jF$k2jhB0?4mm#fzGKkuY+`5FX6#1l7mR%$VIWifRVe3Kfhh#KfVF*~US;4-3SRx;}2FHoHdoMp^I_!C`hW{&Z<XsVHqU|N~?c@<@+ZmZgfDTwI@hMk<o7sFM*c3cxntVaNlKVG4uk}cmeFclu#e1|3qBXox0vqn%%fwu8sivhFpV6y0B^~RmY57UStPoT;+qNIJY-ShknlB0F>P8_2_qRTxPB-TclI6LiAhWmDQL6d1mWwZ67!}4klm|XcgaAZzyu(H2Ls~5^k_I~DkwJF?g+XZx2#U@W(Kz(|4tX;JtcnI<~_>6rzz2%a9o71u&V;!A*>GX-S)33aG{`5I*Pp+_KG$hu#S{kS{5TIPgSBC?4@7}tS4z?|8>wuJHS)NkL19;L`5SAKjHfcGoP+Szszq@8NDxx-=RoEw<#yl5DObw)X1<uwEl(s-~3-lH4yq{dlYmR~rQC8^=ps|H;tZ@FVHfG`RiuHlzD}_Ab5hB7RYj!VCysUf5BtIiq&~$)L;7VI)ZZH&Q(pQ1MY)67U8|gBDtVS{-nx>Plzu5WoIy72BvJ<AfGiJmwP*b)y65-I6xvu@0n0a=1;4Bhbvz3ay#f61xcZHUjY%`0kCgKD?dPv6Iy#81(l;h(AqsgZUy2)=G5WhMyytkKqu(pb2uc0d`s}b!qnibf|M9XL;)9gVd(|5aeOTU+7;@GqiXd4!46m+Y$M1^Yc10%kqF_P?uUltz!^*%;3+`Oc7C`p+zncDSx?S1FAPN_FQp0!)Vs!=iG4D9Zj3;|VT7nh;e2&7nY*L4kuluM<3k7kE4U2UyB-bPCv&(@%b=){e2b?a)Ia19BtejzYYXKT%!MPWSEux0b1lvN^l*uje7ojUj=2xD!MC%<lKQY;bFC66^5dn}Pii)W6I+_kS;q^9&i-GZ2qZqPL7%wZa3V#Hnq3ecg`nP1T=efYk&?8hP<v19RGC%pRt+7xmm9@Knqyv`bSA5E|xAVwT9XLdQ~U5+&Mn`jBgSf6lGd;QD7`}fHn$TF75r7=Ai-&fI9S-b0}?d+5?{x?v`gZBov)&seDdVCLq6*&>~hMVSP?E<6~e>W8dT}`>t0uCYG^4>bW43D^6b)bE##5bKPlW(-tASl)Pa_KVJjS(tg8tpTB!_7HZQExFhQPVTyAtn9fk_xAcm#TAR<+_?_!42G8!E<2mGSdVZr))Y_=cK0MvcI{EP^+PBNLapIn~pM_BPLlNob60OIbAKP0z%8JPufH2L};Zn<;49i>nTuUO%8L$ZxY5YWNbh-XxDIm8W%8h5dbj*g8$)n3Vv+gkdQ4Ct7EKl|8f@yH8~dQK$H=$C<|B-b;V}bY~6FN7s{kLa%ElF=5luR$HQgQffG(Im?ZQWrLClKU0q9B#P4$!($!E9zd+5+5@E_D0?h^1Y$fp{69qahsB%v-Jc)wu6C%h|+uDCgDhXwKuG5&4ZW(=Bv0{42uAN<B(G!JeERje;&Q-|F9Y<e49TAI?fGPKEB?DDP>D8TZKMfL9SOAw#M%Y79FxlH?b!}1{rW3XW`G}X4u?U~Uy~-aBZ^^$hEjPZ^Dlk#r5DO#X*4xct@<wVWzXoouUL`nFW)%n;eI?XzaBQOLuB2Jm9x$P$WlU0#qMb0c6HIAPY((pvgtAm!o(9uBUF>z{oBe6pzBC*uyE`Ro$`00NH@R0`iWNL??v@x%(GbmAJr^aP-M}EQRem(m%Hg}RZ`4skMJ~!{g^dm^P*ICVnO>)YuLYrytdl4^NEsR(OV_iLyWztsiDe9uOCnoV95Chyw1p8!shh<_@~WW7KmptcrZm+c3OJ|I*xKQYg<@?h%~rEFmnA0wDgW^FPtO6>?N5|qmZDP$<v23bQ211o%c%^1xrg?G$c+*!THT42%Cf5{RdhI}-Y6~@j_WsEQ4mg8xzMdA2oI|_<R$GY%`;+OmAU?@!y{u)U#Q5=W{2DfCMCrYHwEu{l!Byoj@uOdz&{%3&`r?`{;{C&&83g!^F;KrUmDlnC!$yU(nJszp7)OgQHBzTRAO*Y{@o@>>jvH^)u)=l2ar2AC5vlEWf*&<!i?x&hyCWC5X(G$+9#IJm&#Z;wC_Njizkbz+h?_X$TUuPunZR~OSshdtQIV+3nD^T3KjxR0?$2|?4k3$Bwp^hwWUyeC()qQMrCx9gUk`5sjBz^S8brt_VPgsY(53Km;~|-%9tZcRFGUrnbJ9(<dva$?pZz;(pH$hudk<b%TOnLsVibAUuYO`vR*7ef9?PlIWt=bca^{AcZ2(zZL6KZin968Y?R<XlL=f~-fYDoQu}L9W;hCFY|ysTVET5pmWA&zH5(>*8^OkES(d=b``wVe`~nO&zn}H4Dor8Amd$O4!M%;LUgG9v^T<iNS}Sh`H%<55G-F}}nvuGY$?j9i^t#?$Y7%x4-o&IOYCG^-kOP^!mgF^Pkgm%$z&3P0^KFo$rPyJ4lbkJ^tqmz5umH(Y(epT^6^b&$GwNc$Tg_Q)2~6uuQyV!26A!5S>Xwa4wa{$yUC7MTah@dPZxpd+C~=SNBpyowPe&y5mpPHcgVF=QcX*1Mn(5EALsAWg98!at0fuT0xwOQIXU{G7iMLj@J(yv3H;HbHT&f;T`LHf6Im;0`Qw%Q1<^Ksi#*=Oz$(;fkp1C`y3V1M?x~L<$TUg?5ILj#|V;WtrRz~Y6Ca{#O=|)o_BtdpljH20W!XOq0V=G=P`9^1oij3V1{F6<_=1ZClep^s`{QLjq(*GN9(f?!246rEL`{n{8CS+O{xH~0U70fA<f`}1$v~TV(7hm!9BaNH<mcwjnz;a;GVZdhaCY1In8oFTLau~})2`9pYY?m+TkiapQJ~SjWcMKs{5!gvKWzj*rL{M|9P;?a~Q0M-WdHUat^U8&Gwb|-VOD}R2M?{89He?5c0%^0>>{Jn{$in;1T1PB0N2|kO{%r+&7C8Q%fdbYhm8*`vXcA%Fat0Q|dfTcrtZCcSJp6-<+Uz?}fk9BF*~8X+7IGaNL1x<Rc|UixYP2m|;b%;vZ4-Rv9?D3O*kann<VjrL6JFR(06IY%XFT$&kez_sfKyoRZ@RsFuh5I8x{jkOZTNDOcBsl_88j%6x4rzWu)LH}mH>3|E+YU1PW&_rri&A~J543cb^6@43@`5lzCmG?%38AwcAP=qdFRgK&(@Wf_nj{XTgL7s1AosMQ=#-JiH^`>#z6PD&asu63Mr<>E3}|gIE5CmNlE1jeOw32TvS_G7SR+xhqX$iPmFp8k$ZeeYD^pIFvra<`P7>``d3@?AZRW2+Xs8VqiX0STv!BodZszM*k0@*i|U4jPB(7E-7YL-{NAj`EkfXhQs-k5<$H^bM)RV+i|-)b?;KY($zl3dJz`E?d8!hc2vqQ7*a2c57p6Lu5#hBB^R`n2`h;4Gv-9m4-+Q`valUuaqj79}FY35v=8Yn@$$?|}<v(OaTuQ+bEhq2?8X;Xc8sBP(dbG^=g7h%CtbHF71giKj-GE`zGKc$<k<gbLjdV`e@Hv^^1n|lzLa=jA(|_P-<#wAVDgu57h4@|X|M1VBc<!aszvzzzXk`Qc>%hRp3t^!#U!6q{(&CF;HY2~av8Qb+xaW>~2b(Eh6jotJC(uT))}%^ek(Tn>(@3`m*aLOL;by3$l3E}^Ni{)U!Ai4EYHaAj)eFEdW>@`!?8a@~T~pM5cN+0#)_!e;SJSX0y~X*yF<mn&FiCJ(fESa!TDxnVMJOuHpFc(G&l`8p^Yp>`VEsd)lI3!i=(0SOm0mIFlzoABu00R(OM&w|-u^A0YYYn~U|8#sq&x``X)=XQr3HR9_<VElFK;=iq_$US(3(pzv2n!Gq+WASE_)7^L;3<k`~5=no&G_AM~elr()q6s2cKN~`U^7H+~Dvc_pS`Ku97L<t&QF5>)(CtPXYHl*FlCu%mr~WkmnbH3PJj$LBh-RW_7mJ?g9U$$bvoCh?nTh(w}Sg(6a(w5+81K+Y5!)R?Y#pK2ki>KM7+dV4#IF{qW3*8JNOqt$!Yg_+^j;=EF1e9|~F)o@>sws_^P8OiFm>wKfQ<;hA&IpU25^f3Vop#S)x5q(-qe#vgGjJoCeN<y`!KF2=1|9G>}6tKL4@hGo#Ihi9JaF81caGYBC6a*P*ay=37(;UUl!P-B1GjF-bRFVJa)e-p%S{Y79Cr(hGCg(FP}ZCRLUKi9qpy@G=d^taQQhdqk`S<i5};hFOw`<-ug!ZR;bS1`H~Ro@1V+F7|cUtH`r=XKpF)P|>?k}pV$&%N~O$sbOieD$SQ&!SQH39syZzg~;0jXF^HbM$nqF&ZC+r<3^9Xf#G^N8srcJsqw$;%DILG(N@8#G{QFczT}lJrl=`QF!_Rr;HER5hU~lN_jZ0*J|)|o>Ib?#dWlnC1Ij~__i|EzCG~5dXO<qPd8i5{`546>GKV8hMiXquoiRgEs_9M)Tuo*1>!a0Vc@0tMsb0>Xy^F>ou#B0enAF3h*n04ib^<t8XZCH0B|f+OICx+Nw$aFMiDGsK1V>o>=%%@pyRd`ms5efq9yCPoYH`Z1AKbUR~;(0ms@eS7}uL9i<mtSczm1MBBh(gVK+^>Zk(Hr&ZcUbRLG?vQ-yvsY5OY$Xm|7O&L8fo$m|FlePi?S|NZ68y~}LQh@nL2lyU1C2ouG^&eaV>uR;Ku?Luky{VN>99?$3`7k_XS7@Wcbz=Yej<4l@rXqXr#HJpiII^dMrfb}tqfGD*LH06)zUw*-bMEoCqMFmFmFTbe6W@ylz6T@vw1v+)v<fGenfe3Y}fTtYDpbu4xiKA&iJ`LpN<4$PcT;?CB-GTD}tv1SOPxF1oqIfv?^H+t(_rAho2|7-#ZxvwU-1*Z+xj+GIeYSv+B!#ig#h`Gg;LR_#YIE>$>+0a0yZWt%L9%w={=86v7Y>eswwI%fJPSqFL5RLg(*StkL?R>zs|$ElbMGjgn{TTjtC2pHb3#@$A?Ukb3(xe6FX-?c<fJ_$^++k1p3bo&rDrpmkPzW?mzB&+<4E^VbPS#0qcBJ`--~8YC}f*B9?^8NQYDJ$n`=0)0^wmrFzYY9_{wRsEqG<#B7N`sweeb9f5r<!YK3_}Q9DvPdKlkx#pcVgYIStx2-;jQG1a@(WxXRcTX4ec$iA!KgnA)0BkZ?3;Y_>VZ!d%>RZfGXP`i-CP|=w%AkpiHV1;z&58nF{De+=hK!1Wq>*$5YBzIAc%Ro~|o~Vhqc(4>A(OJ)EJdG&}kN^5`@EN+mYz*E<t)|#pJid2@WGa`-5L2Iz8~u=Cq6DFeD2MS86Wy~Y?P7#^MktTX1Wd2BdIqzm4}_w6Ez3w!=o*xOeC!zx<CqNOL42?#cM7vvS5WMknO90FuN05Z47@SC1e3~Aj&Dgjwrk~=gtK~W(;$)+1=W-$V7)N-_3hm^FCnBMZUvuwgu8}}`)6B)ozEWb+<j;PD-HhT3Q50wOhAZKH8cM6M}lE{K(`5pa~7`npgxTIXQXDX4vgo8=Iq=&2HH8t;Q2jYY^78J_5LJCa~Dt?^yQEw-%qhsqKO^^41*p{QeYs%!)bP;H1363KV6i0DPD!u3vw00Qx8iA$Znud7IUHuA#Vq!gX%up(jF<YK(j%za7a)IRj-$QTyKmujv}VD&KLJVu=aI|@!H|BBS&l-Y?TsO#CeLj14S0A^?zRMp)4~Vj)n)v5mL$>n_s{qCI^Y6{*!LC!)T<sUfJIK#1NidipkXg1~6XAo_Q-BCrN5>?J?D=Tzpq!R$fkQ)}2TlGI%<cU}2DB3J#NE57Cq_L_u@>V@dOxeD@J~$NG+k8+ey87_!?DI1O(0gnVA0NGuq`$uIzPeNZi#I#{Z}jxyrDD3RVlzvF#mG$p(^#1uu&{^y?EGj;@PFF@w<H2G<%R{_ugRl%XHXz&afCcXjdf<6K3a`+W)UP-o>x^F@*hdv`VUSO~6R0T;!FbUK`wGs=*I6i6iXqRr4VP}I<Mni7zu-0~pC<eHfF>DdcqlZ+*dknivU`#OcXvH}|4otihH$L1yQF#9P3$!x-h&ITuz~UObW68{jZAHVpZBC4G;O08|ND4Pb(foIg5Boxd4OGiUsfI`^uGY{(LL$<yp(`iTOUqhTRJ6UU=Ay(aO&OERsZTNwT&T4kDIGT{YdKn<e?lc>EXPEbWXW|YHrqn8<u8YOE;|r1Y5S%0b6hJ7NUBBlFdZxfBP!tw-0{R`E82<OT9d|Nj4M%YrQK9LU58z+JR6N>3N9-LOULKRGu^m)!I5_(U(+qlKjKJ{|6geDNm}r+7bTP!(!he)v!|?+oiS(q4(C+5t=TM#Cl7g*TD~kV{h-^dlLpJrP;TWaJ^1*FM>dXu5;mF_RbU~~{*xj$8Sx`6)6h9C??elw<2~aAky0o&5&g?AxJvq$U+8+(50wt%3@LvF8xl!!QRHY@cmG?b+lEH=S9Hghdva!#LyB*mT{%#&+H<JEkw>a{ak;b78pkWsor<o-2_fTFXp*zDOR_}qz%T*^i&s2RHB*eFw!RjZdyqi4-))1O1hw#%z8khhG*%|?NG9|Na-^Saw$8>Ng)y-aUWSyLn2+{y&%wmYy<GRTOhH6|%^7+F9#m3df=e6a>;~w!%KQ??q~?r46lE0WAX9g3^n8(y=J6u*Z#T=SSlz*Kpm}q`7bZ*079}}1T`p&kL)mI{DLfpG1Am*Sj9B#?B_r{XDX|ScBtCeFZUg(V>A<2M)+FX=qs)$ATIlR)qN;*J#Yu74ju)CD;cyteQ54>-=R~<migHRlXb+Z%cIxor)B_Uck0rz^a9i{x7Ev%`yQA)^*K&v=TukdO0e3!GxnxMLXwbS=wA%Ruh2RXDLV(>bR_8gt9NuiUgEdakd;IAK6+J}iHMc?;8eow`lun7}4l%6pLXm3uyFJ$y{&Wq!)ZFHzHPRU?`eM=w(>0Ar6r{Psq+Jm+*lMdfztU@pN{=rhn{kg}B?Xc(^u2E`UH3xk-yoR6HGr;~c%S#^GJ<S`-r(ll!RD3@>S&*P_Np3X5vcouRkd%ng|HihHXm;Gdf##a((S-enx+DKR<*qGn+71jL`HC4MC0}Xgh$GpS_g5I%q`lr#h&7xNk*XdZ+rU{7evZe6u1XEx-+tWwMTIUO^(oWvgm-7UUCFHk0XaLA8&FTXl0Wpx#X*E{Y<sRqC(iUx81xsMPo#^l{9loH!@QdGnHfugERjfO{d!gU3#(&L1ITij+--mPOvcQ4~(q{9}Eu0!(_D@K`sQ)=Ck{#Tzmgh#>Jsvbw1y;OV|({?BjZ2=f)L+Mt<iu`Zj7T2%}*WHZUvUB&i7=jq!91+b~UIpyGK;e6)<g;hiLvG0I3fnM`UsD3iI8Jp|g3B9SRo;gp@NLf*dUSkqtZkgH?%bW$EQjgpt3$+8I|w>ryiMY+lws?J`H?!rygN5+DB5C|5wOM<5~#gL6>eB|*w=jox-jlvDyS`1;gJs+cb=Tx)TnXj&#g~xP^LEfsGJqnkrPw(z6#}apicQ0N@liBNQlKEjI>a3nlZ&yq0!iJr$H~ZMCvcp=Ikp4_;J~G_P&Tn<h-PTCAx}Vad#J$#YrdtqJ!VuBcs#46f)?Vnq$aoT_mC{iL_ncyb<@pR<6yZNp<x<*apDekbxK@{*vUnYJd|F!>;X>h-WaOAirmjpu`4w%X1kcd)5$|a)YshpgtJFvQ!(D>wr2PWhotdu58w$74`+xuN{=a%7IIk$jt<p^!o*QPc&zNp41Cdz|CoeL+nrR_(xr5D*yd=-e8)regAQTEONnE@nxKxmcHh*96)M=?X<;}-S@jL;G4IUvV!eHxlhM#H@swU-C6@2slR>2EK2w=*t#0H+SD%R^ntWwhJB=2~uj}b-~JR-uNUaR>ac!b_>nHH;9Pz3R15CRo)((|aBe7yZz1m;Q|sZGW1B$ARRnrcoda1EfjpS7^Qts7WSQ<F9dCuI06!3ok~u#>}`G7Nrl_CWXsaoq`EjK{%j_q9G+pmky^7>m0K%2M2volKi*<`nANi5W7ZXZamSks87*dr7i&ss*J_FA&mmu1)^KXze)SH#~~0OQ>y};$UeF5k8b5B)>dfa__d2e>ADu0+m*FVHIj3AiUKBjwc5}&QTXh20g$6=z;Kn?G$oAX=*UtnrrVaUNF>nES?8y&136Pnh4ccBrRy3Zv)41k4C&8qc1spCDFarEcpN$X(8#9DP)*HHfFUxT{p_CS&Vy6v6fW1SzW>8Vz~jEm6zy;_sz}Qg~7(ZnVaCjhgZr8Yj_4{96Y!_xVNde0pj@T*dBH_IiiRiL*%2h2SR51h^EsG{Qc{|5HQu0q(Ghhh*!p&kjMYe2EnrZ{ysJ8gG(5(F3aUXk8ixtjuI>iPTa5~EGU%YWcwgTqDc&uiF^t_7U^0vl~rF5FC_qG)61RIy-%{gTN9tvWY!e8^m;&$9@y!wTv(+<*2d4Mmhar(dFPS-D0B@UfjR3rCKSF86%K8oq+Czd6|UWl4X7n7V4&|i6cjJzoT3t{&E!D3AFjAWKkP$BmH=i2R~i;i(*TFV9-b_b0iBfQnfW^=83qwVrRK0;mvU$jd4=qJ@~hojm(u|lWz)scT>qo`y!qwM)@{W8WgOPR&c;<0HPwlxYJsyl@g|e5Lp*g7%m%V!Sazv^7dFBfav~IJ&~yY6y>|mzOaP3VUuJv3DCy#7t)I1o)6xLYv73Hba(vPd!jXAkNVUy|eaL90OgOT1#45#)jU@v;zZ5t6*%dzD?#9SoT6L_=h)~1S1d5J027~YJ`eYTK-bVBh%`)T~pP6XnjKg!)+6B|B?@atN<|L(fB0lD&j#MJ`CX+WBkbLah3czIMj8<;>653vl;(0pGEH>y&7zO*wJCD?``K-iDPW4iV;F4iuzFqB0u!SYOa!rp+Ew06UW_@<lbT~dTGoB+arHUABj5m&C?~?i$n01~(h1;Aml=4)R-*gM>ho6Zvir<&Q!)l9C9u8G^C=Tf=JM@yt60njDo;g-O+Gy-wKvVh2kHFYN#Ydm1&Ww6w-Sph4W_9+pDr#|C``EIxYThGOv)c*V4?wh67yF2GAWn=St-zVaSXR{Jlv}CgMQg4~HOy{mX&;Mc;;i{r`|40#Mw)sWqccfHktEJ1(orO9s2>65P|I&`x`S~%+8DJmB$Z$0%J`Jlt%-G)W1_gHrp-z`)Z$7w_xBQo@m4_f9*^AXs!W9){)u{y?xQ4cC2Om-Ztncru-k~5d!dwU4c)+Hwq^)_X4i?-soz|%sg_%pQHgN&Y3?m<arpxA6I@qi%}z?EBAtdK9eV}i$pWvq3aio-bQ~@mD)4=md0V2lyl<GdW0kd(4k?Q$a%cYAEqiMEh*uEwX)lXbbPo$o*ACe|I+WcJMQv)To!JfY)VdiLDde`9edog-olpXLZoSw$-9k~j{tNx$9C;+;%gjrDWgC;+!E^6*S@}b?{=%xZ-gN6wgNNyiRZHAImC)BSB7@>3N;&Q_5={u|vogU;=<&7is5+&lnKYJ9aO+HE=iNNJg$-HfDaUC1`@ZE8uT%$@$lHh`-opV$-osIak2ZMnx$mBQ_!~hlq7CF0xh8F0eSA;Fsvq1CpCkWAM-Ltjim7%eAPE;e!@f)v9L<!$Qkb!z!YSI#Di+d%sEM75#jDz23>2z8d};gtz}PpD{-7ZE66kw)ci7W5vKEY-4oc(lbtW|wX)W9srwrZ^B6oL4vKfgM?|8=Z{UzfFOCgbk?aJRYyhWNSSmikEv@9Su%|>4Na(iwjAbpo2=a1wyXALJs3$K0a_|E#iY{IvRKkF>T%@nt01@cCCr)D6&7kOTKFf!K-{>?WRn*C_p83ZXhZC<D0dwJV*F#FLucQ#IG-PLvrKQcy7I*g-NdNxu;s0`0W)Vef^MizP<tpeX93eT@}<kt`575WimtO+lrxxf%FsE61Twc^)bP!I-!4pN+8eQWnk2Z1AdMM?KEr%k{eLjjc4KT7)7nEo}ce@$>$BSeu-EDWFm%dQNG=6kuQnl`N&IFn|t-kfcsnHR5nRB&WSMH()L&pIkF0_V|z5O{mvH)YfM+0zVCGa<7W$~ieA{_NV7@yw%-WU+%MGusiF_D|(vtml(FIoS+fHG8Igk&SAVF&LTPH=5mEKhpOf6l6q{Rt4Nb-uzVo7|Y<+)v^ROA~pPjOJqL(Xk+Ko`~J>{>pI9|VfWp;yEpCxg~y+LK6vLtqXGN+3n5sgIJ;lKpxn1MNa^;*#_pS!;9rgm{m}7T8}7gk!_Yw}C?2sINEGw!S%nEVEzf>J<P*>lvQNaTsUlWF5vQkG25g3ghL*VoP?7SK-2@D2r2XQ3<#`2fu_`47i940NeX-Sx(Kvm+SzGaS-r_55{-D#nT)p^X*smb}i*!L%I?SJ{^*X;mQ|=LF$~;b}G14%Q28xW5AOM*msrF*G7Bd8SBt0_l@~mPNlplf5BjA4B14IQN|17la;==fXib~`QB>E|gn5%P-4BY0Ln!L!&qcj*QLquD7iS<5D2DE6vi0aFiQG0L_Pmr*uCsLlQ_TqDK3oYE2n*9|_j<0Zp`DL8QkQ(eUJ-<|*Zkx`<qk;NZoMt~DAF}ysEuL%7!}29VGtaCfYt4uv`M#_!PmimNj_-|)j*S%_Z*O9p8|0arA3;I%pvptP7Ki^AzPa{i3K8$DF=qO>q&`ku=xF1ci`v-#Jn#7m@4?T&fEaG_kJ!okv*9;ZM1&EGBdE;6cnyV&8<RTUEJQ5ji-!)`;4D0e!DyC*w~#O1eLLw+$w*3QtKlNI#cB73M0so`D_=-iS!eBox(y1;K4H?2T;I}kX4RD{iQ((ByK(CDYbVa0fBEz)=g;k3SeC^1_Y>!chv8<tkfq-aOGk3dV2J!O_&9$^a9r9m6q2>Fp{LfP?Y!B5IdkgtFDt|${4AQckI9_O9G1E0)Z%anUJ~hE1!d_D@-xdCmPKG(RAfD8pSwkPN%$qHF1QVI+GIDL49-(+XQ+lJ?LpeaP5R`R_bOp)GQlleea;ZhAx%jcnk{IUHGz;1Inq{{Pq!l8WnXexOeQPtgwrXTQ^bT*G;O={_}RDRS|`ocen|&k{9{N5rFdbTi(6Q7hRy6{Oq`x((i^xQ-#HBY`((^3C>#uFfKF!UvuF7<7bvFZXP>DJOrsf~su1lg);Uly#Y!yfzIA2i+SQ$p?-Il#+6v#eJoxih6i1G%vN#%^QF}N})P81*b9Wpu?_6+fJ8gq<AQJlIxhCwIyn88tupIAo<&^Gtrq9fbm&Rtk_3hzI_2{wEF$`5=dB3CUAh{Xx2ozn{_OWmbUE2?i2YG($G)!o8vrsf9>6rtgKYLkFB4Wvs@OI9}#sV37Wwz~7IJP~q`Z2l3;PyfAh9Bv@H)-;dT5eWJiQBS?nZt*VjC+X@me%^J+5Qw`fH9IlS6srMA*h66zYY8=2s2VV!S|78f@JK5Ok<%`*Op<ok0aM!Xp|tNd7I>J9-SF);Kl4DB7{U#E&hUfecHyU6czyJAO-tBaK_nry)s5&uOug9X9QB2VT(`aJy=RJz!dBQL9H?9301*vu29D~`Cy4h?LkZsgyR^k0(zFoScmi_jY)DwV@{|68MkMJekxDzLx*sEC0{}B_Scxi*bHrp8sLfVrZH(=pbiqJsw=}lR>pSTxg*Z|Hp&XS_RF4-!coaVoDh5!2UtZb4xT&l%Bg5<Ea%9wH>iqpOX<R@;FWyDZ!}EG^QiO}2lI&|e>?t)ySskpuqrO<lZbkBwW!@mUD4n_9b`p(CUIIrbk|hZe8dpAcE_qIRItdUiktR71%%~E09SN8!$~^YsC#U36rG$?R}#EJO@ZGrN(<E&xbVrT&uM2$O+9(!mjWouxVkN;V<HN+^HfF0i%Fo$*Q+bI7MeA-@|F@ZgP_okWiTux7ZgwX96@bFy~PCsk}y>xa2Y)Wk|P&7#oBpB8F0(cZeSKky%ryd8?;DL%VTV8{F#Xwf71(Mk8)k|hXEN;VI67T!1TwDh-DRgwah+fAO73Wbr{FR0pznuAk<XOM;lZ5KA<bCl|Q%Nj8hkgm_RTlR5~$bH-VI>;7Vw76${JFu;9ehTIq*ia=5TRb9pHlJ|`1*1DCCD;92)T+gPv=IcyfC)8+wbXlHvaLBF)setuFl$P;K1pFqWItBOjQv*@}G6x^emMLuxSb$G&49{0Vu_A>TV_CpCJ4qHE*4?o3=2Gpv(vt_YkbBjfGw+@tAlJ{Cwm-SYxxsC`ZHXxj{+hY!^gUWk9Gn;np=S=B-lF<dwB&)9Vlon54?8Cgrb)7&-7jA8V1;TdD;@M-z0&5Nzd-3^hwFXo@>$}9u+eNbLd8L+0qlv6Dc)VeEWR5K>fT7*$>@3t4rEDPVp?B?)^5(&ajP}51xA|qD=!L}vr_D!(=E&&f#8{ASS=P7@t8Jh2G(I{cy(BzKA>f%njL=+s-d#ESX(_`z*$~jaSfvtTk~Ksp>Pw`h^2QIAjuZ;xqle)C4~}}lNNFNX#dy^MTM$A&tIMl?@gzuQ?FH+T^t6_Ie-`noQHldGrq$BuVhfn%JCwT?B74hmXi~IrE-XkIp^R@+9aLG%#wB3Ayk#a&{^Gg^a5RhOhx9<*BrCDVn8s5|eBW#|W8j{_|ANB{1K4fPzbtRv#l%;>(F7LCxvO{z1SSnaR#05=gX6N*ADnPiDj8^eszC|FSu^<-f*2p3kA#TzRXQ?i1EVO6u@P=uG77aclWa`<AcYq!(`yZ)HN7~zAOpSz;(BlR2+L4Xl!Bgbqou=uc2?-DGc3(wQmpL}e^w4g>WM&9G`5mE!;~PcSm}0^C*f+7F;k4DPUTt)CTle-nX<LZObI`uRbR>qP2#N7sn*y4?#0@Cvoq7KcI(Vc`2JFRpm;y)%dgbIQv2NNHw<Aya257#LXfm`c0@7`TU4`x_jSA32Hks29h2jHT<!9nl~nw@L^r&^*Q&jKoTLW443r}oUpok#PKpjNp#?0E>P*tKgK)53uGYG3-$R$Yn|F8C|A<kyGwkg1%%bQd)D4lDxn=;lv)z|V6SOvC9+>BdrOVF@|B89J6e5>lh0p*+8AQWFM$|k~#{)b*Dxw~#=eWaLW8SpJ+bLgPdW1RNE)<}Aex;n86p+w(O7=%ac=BaTQJ|ygQxv5vgCz5KpUdGA?9VQN<fH_SS`I0pUD*5EE*;tIA%msmjh*e#vBy9WLJd%dXsp^csx-cjD2fF4V-jEBJ?jZpa(O$SeU2CD>V8djn9j<yYAI?-l9^0D!{mSm!*}3BbS^3PT->PwWuw_%x-K!KLqPv^1c*i#!N0Dn`t5e}5Ls7b*+ZTYWtlulERS`oIM>xAM8yl&S-4pCFQNe*c{zIFMOcT4##62lPb^VXW4X47{(Yi`bD)Am^Hbv`UYj?SZHjnJesk$#&$c0k>6kWPgxxrA<aJ?!6~zA4>=T|W6Mehz8cB$U&RMBa-?~&_pX6k2y!T`{9Q0Jq?&VNQxw-v#`$l2s?gK-a_8bmt6ldN2?WJVa#n#@L6CUY>LxtTN_Xk^>PC@<lEXa)0bTNk|2F@BS!VK4v>PgrsJLlU!m~YQi=TSpu;nulJG{K^V+~lF1>yqs}PF1?RP$x3Kki}ApP}uFsFfBA&&0D}j@;(H}91-1~Iyw@|CdgP(WKL=%`I*IjU&BkI&+K#bBH`>LFhRJKP6)d%Dh(EH&27HmOY2Be`<y<F<Jo^Qb#BiT64$i);G`|cG>7hVYNtvLW@4|R&o2X6?PI7_+y8EZV~qqZ5kG4%g1>n%OmDNs;w&tSYVX?*M~2R2GMi0L<w)apfY9WyRDv|ku&!rVkDWeAr<D%#`T6!T$AI!B7L>UH+_|^D`)h>mzIT83^}9RUHwM4Hjkb|HZ`?<`x7~ODVxeDfyo{X(mv+~;)gFu32#|_gVg7sv5fMK85?${R{|#8(;PyJ<W~^^Ket3U)tR34Fy4R`JaB#<mDN>z#K)PLsrYhzxkBji7D2u327t-qYUaodw0(*!zN|#u=Sz=`-?ojYcXqT!`S041<Vz&z3GmYd)*-TP=JR$Vabnyo%<y4cD`=ifB&1Vy3WO$(Us~6&7rNJ`oz{+`o66dNtzB+xr-DM?$(=8`1(Of#A1T}G5Qth&S<BTZb)rHAu5W4rPFgrhp+Y2$AsRYapG6c32l>SU#CY|Ex;?Z(%q7s`wk6&me=Z2T1=o3*fXmJSZZBnv_cM-*j^EJKTA4%{qoO(6W*p?|d{sVh=r;6I;^KBv<x8{_`FJ>{c*fpvlzGUvlJ)2cwtd!g9802-Z$xH2xjh)Mv3p>BPO}1P35v{ODUr(l54BU^ww%)(L^P6pso^osOU<38{>{u{(4`eXn427Mye+z4y@EzZ|i);Jcb*kdlC4|pFe;4?A?}`iW*z1UbM%G|3DHvImNja$F&x>qsVxQM@hSFibb1<C|jia92)V?FNkQ8un1am0Z{^Pa<#z@HpmXU119<9VbNuhGm#D-WAY+n~gBD>0wUgxQF+p=rc30Jt<mBira0L87O?HaGe2sMIp`bwJeOmj$djLn_b8;yt8%fQ1^lS18-lFB>*)`H~4Ep|{B!<7-A8*z|^LPy~^bZ9Kt$2idtz-P*4f6$RnFA^4iuX9k1QxcYCRBwRiFs9~f^KEDz`>f<$;bqv(3y<kwx19Y&l>B05qVH;C1K|bR=Ww2~e{dO^V$?^eVX;$3-Oc`W@Cma8=c1EJ#DVdxJMP9r<7lIreaAg9did~>8OH>~+;x}6!m-g%MM1?dr|Vk<i5ZGGOK<$!;KOx_ssyLOe|ZP?eHQ>m8({DVl-;5a9}d02y?+&4CA1+z-;C}5hHyV9NPKo__r2@LfY^l8fcAMQk;u#vh&&VlV@W{mmNZA<G{GcdjL>SyPl9o7FhxHv1?sO$&iYIzD!bDz3#4>-1pnhkb{QWHp6(xlR6#f~YJJyXYK}qz9~*vfDLBN2bMyqg4FYHGGEG*;CXP0q8D*POr`6SP#snb4)`t8a3~?UFbm2{_4+--q#BJ%ZP=U%xNo=-I4vV9WH81%41h_p`EDYYb3vw%7Sp(4k`TTt%*&?d(wW|acr->GUjxlm&VXQb>IMatE+`G_kcPPH6QugY2n1`%Lw;0Hx%61$e&_X`G+OHS-ZJ?v>5}LQr?kZ>W-bycQ_ribfwOe7oxe$jK4J4ka)-Hf-u+YJ<<za6Q<GX^uz)@c@^74FhMxF98emQ?YHGz6tkK+zLt1m6J#WfaTk;U52@BAG4@xRt?&!4^+*A~$f{k3iz8rieosn#wm&i9)g{tlu57ml0`o35)?&sDTp?8oQf_g*o6F-=#8^5qE2;TdU3c;-jld5oP40zkD}#}4=O$J4E)X17gXT#!UOScX<dTsS=QQoDBHc^KZj5h_YQRleuC?F(_s8l0z2zw!e#IywDcPDkF$(6+_t)2&(5*2foPuYh(JyYGTfb{*AdyYJpD3l$f3ucK^7@tN-w1{-e^>3y{^c>DV9#*M<@=JmlR>;7Q-EBN^~W82-{{r#_YuHI1rpjz?rbZsuKU6}45%Ci+{4;IYUx<V<yBj1e;kR+u>bWZ;D?Lz7C_GU4wEp+UA{X-N8@rz&>;)_lDuqT^#2ATL6@B$-*$K7633Ku%lHNL8j5`<G^<a+w%dmvaYw}6r1Cf%&ggB;k6P8X?f)5~~$RBzAHM>ym4BEL;wD;-orgn=58m_{CbsmOWP3VHQk9}d?4Dx)ex35VOacD5ds3%=d`5Jc-+BtSoS4~=LCA3g-u6BG+DoxU@Z0m0G9#BsrpCZze|eGW1r_dx0Uoh?0bHs~*`dk-k@=W$Dc{Tg8a3X71+F%{_w7wIY;_b}{b1h0zdHOFo%h78lE4+MCiJam(ysI%GY_f)JIC=225?U{9J4au9Inln9({AhYQQ2sL%)k-49&d1f(VrRP7uM)1pLdTzLF9IEmO;`$wN9%*F8|c!9A!7e{g^xIQ2%SUb=@ufC%EIw+E*Hm+O+Ou&BM!Nz+}hZ=3df#%ZxR6DC-li8QTBR6CRD_KU<;$RJUxD7lnv`}pKOpvDQ=b2ImK>~xbSzq*+sjK+4=U2@9BovcKxZ#LIk*^LW|AbH07r=i@bx8VK1ub1#Hx_jAg*gz1UsocjMUSq#^J@49^=QNI@@QGbhLfubv|agK`ICVwr*l$hgbRR=vIK+rc-tzaqzDTJJu`Ru<`tj*|qQ9KhKR2C#r?BP8G3>v$6UY)i2TJah_RBkI2~tzQ~Ha^!#9JbL690wQb=Ht!TlV~78-u=CbK4DbBlb+j|1IIL<`obeJ#av61s>>|wAGWg=<>O~lvpT~9c>iNa_`ExZGqE_1Ew@2@z<zi0~U?%5Yw$p7QaF8m%Q4P|&JnydAh`$%BOV#E)E(d)?3MLy}Sbk6~{nvUAOs!j;UXJL!mIs&BFZn(v-?fyroVGn?lUWKDrvnY5q&N-|{H!in>N|K0gWts_zML+P@{CPj9$lL>0yEje;j=P_lLg<4tcp!}L3tTD0BSs(<kp=;=E&&p7pZ~RDjowk!9v?GbPoS#ginN~i_TC&H&+q`tWW_fT)>J|fbOq5*ojWV2^afn8ly|auHr2YC3(tPe`gn4xQfjpqzxbOHU9l!VdtHH-Mw`MAyKVkE7H;P7`2GS8;dJ4{4^{VSZxdn@%0z7YzOx?Q1hyQ9JVkbhu*tiC#OAI<>P2%>5R$V{bJKP^UwK)J^htVO!q2$2ZUCnNxw_X@1Hr<L|}vP%*$|I{Ry!fL7#-ruu}O|(k_D~ydrzlK-s7{lnc^!1R2W~^J=HnXlx5P<f@CW=R(`cBqU?KkfPLs><AL|nNuvrpA$hmWI#rcC94!aM^4vV4@mN@&dSAkg}|%@!IOf>JRCsdX}1*hTAdk)TISo;I>}4;hBiT(Q9+U~>|VK=XbNr>?18PytF_zRdb0&$_H@5JO~Fc@qQ7(JPrr69nj)B(Th|bF?%I}%Z9wlnlB?dYztE5r-(33_2W6XH{ZTHK6+ZH{O?rL1;E0^`?oWCzCt-`;eJr76B>Ie3dFqAJFTED6mdc($`eI%0T@s8q5W&_FWJiS)B^Y4A*7;eB@8AVxc;~J4ozK?Av{?+9cVEB1^YLE{hI0Y?a$|kx<GTti1=@uTzqhgThc6lYYn@QRP?}(PVwer+o{e0rO8Z%B_x&p@vtQr&9jjppJ6d)~6dx_nWI9vgdVWX|cKBjlRe24HzjwK?bNR~7AMP?p%YEHX#tSGs{$g|R=sjhleeXWvR@}b?J^A$`=s65Bb&t@1XluW*x%2KiDSfY8qI>T52+4v=)5B?c^Ubw?RWpX{<hFu06P?iRjlT#W^UmD|z>A<xk^{cnq{!T_uRs3lHX_VGv(d~P%C~_rd<-On$+s>IZv82M>UKW6^!VOa1z?ltT1@1CnN;+IO;UCvlJonYT7XL7SlLr!rzgmTYJwR-x&ECyF5EN~CuSw4(-wqCaw^tg4zO!!Y!NyaIVd7~gYhsLi4~jzQ-1Uz0ZZL{o6zMX?WGLp5lr;}^<@tE*`fY00IwqZ8=pRg$*~4=!=@z~JI*6*z;07_`MgH}>zoh=Q+kErpI~$~bUm!Un|F~~dEt_^2s;xR=x!SKdzbCzZxyJqw=SEt;f3R6PY(xCH?JtXvgB!C(wZ8)d0D<y^v8!dvvB5ub#+rW25Er6x$wG!`$sEl_sW%>TQ?uyyTUQ7HhEn9DYf-(Z&beif}XBj6?={f5-V3K1W;ho#jZ}N57fKLp(&wirrQdVC@zW3^}(ONg2Y7p6~!O6HwGK8+Y~`B3K(eOCV{8_%=_l%yHXa4-UT@O|BP&Xk~4v4`;GP8_dX?w9(&J>b10k9t0aYDW9Ve#ZDmlz7C}U)Up&<1y8!I3>q+$up|L6r^8yL+fddZH!jyy?Y4V4neE#+L^X)*LHLQYxlWtrt7Y4t+4F~YSLm($u(C=;f%n$=;ITN9Tevr-yVJ2xB+fBFHiuQTK6`5;i^N|^0+G}846U!&A`p#WoToN?H4M$-%1l}z5UP&BD0t?(9+(3{at@jQm%F6gkY~FA~;nI;Ue{#)^S74IxCI@FPsPWbYsxWZG9&Op2!fqYKIItH>fg_s;oss9ygDXI%4x8lJWCO6Wq9@Br518welgKPk8d=%AP?CM~!^e+aS5$(eL<o9L^bw>KE(RALhG}Wh{Lw2-)R0uK0S2phh|5f+q8bakZ~jFw6^h*hJMbHSfn}Z1JF^M#22AZ{X$OO#Z*KX-KCT5&h805vgXZnN_nX4bqnl85K!@zarH0yPbZiSTugeN$;1hkrj<Wmq=g?&MJQm36Qah~fD$jl4o40=p%q7PJumWRq|1#a;2)OB041PhY*hI^~C&Ras!7q^4TV{4;9rT^NADQ30M^Tw>T}GN5`{jg?$m7rM?0jew0xB3F%bUM~O0FqG5)dfNOggPEaK*Hl+`P=P0GX%k8UID}mdS`K(3Mmy83x7Eu#Rq=m^~}X2qfbpo4_vq`3_#te|$H9^?exDHzBIfsuj_Ai({1#X{LArkc~#1b>$-UbVoR(0%FP7T|v@vL>g90(msa!(xVOH7t~2txZvS?@afLGS5V|ZZuHUi<G<dgK@pZgLO;v=+^*zpUU&qy_D3|l*ua|`YV*7ECG3XDUP12LAkh-byhKD#H$S!jlS~6;ym=MIn#dm-3u_T0fWU!a>pn|r{>~@J5J0SlZf@YQT&NU<xAiToSpgi}xbpbX6+0XZ48V=A3Z>#vn0P)tTrP|jOaF+rPo@Z}Tj_iQV2ihja;XeasNpi%{tau<v-z@1Tji7xXv58EVwKQF*4AUuE*@oWf!zK0zh5tq()x`Jnme9#lxL|b>wKgRoFA+MH&2}Nc<(|9rNV2lu>0<>25(=H!xIy<b3D6!4Ts&?2KWp@CM?dyFbPIdEKb)WYm72(kx8en#Uzz`%Zgh{S0?LOvgT1ZK=2t9xH)mJbv34JUPJ6y!q@Q5K(!{IU13?lq2R%KL4|~yVksX>=F^|`Rf&A^nRl4<=&t{fqY~kiUBWpe#3j;dQ`;o`sv7D~Q<6Avo$Wisj_J&XorLX{&)_hEuM<r?TE~NLHmguOp&a?Hu@K`9*G54C-5JKG*pFWJYg*k!S9!gJvWqUQ;(EkiDSSzr@A~*ZtoK1A44p=Oc<L#{$D2O+!i%p>pF984mrh5%cjmRl-W(eMug>UjG-Zqk0e_P-?JfesmO2*;z4m;wUikhqjhXS<gnT&It=5~1y>bZ>Om?dEI@*SgL*mjXydY?n^7qGT<MBjeaxEQovS3$VmYzAy7;7A9Jd@Rov5CXSjy6;k(pq#RJ-AHz$?{BlzP@*zbM2+LyP8ov*ULBa6eXFBrt!8dY_w!9W+JOB#w3}XK@TSEhju50<O+FjM(Z+9LpAYB=$?Q!s59C_9<STPN{vm=Xhi}!GcSDn@F9s->Lv%*gNJ?rv=iN4N72+cpObX{khs>?zmp#1-XmBuvVW76n%a)IGTJSF`x|2I@2<oCzw^meT9KbQxVLFrRSD|q*sRh`CTZU%#zxU4Q=Xm~9cIKzBkWkRnsW57q|p(ZTk0w@9Nn8gkCkt*`CWXi8#m%^H?D`7Z*$Eib@>R!A-0&>_D)SUTSlUi-R%ZjhBPcM=q%S~O2iIu!N{>7G&XFRwwYOtbJ}5>c>YALBecbIqMRV3uDz_UhM}RcRhF@n;pe2eR#$<^usJf>ZDnBmuptkd(y-2%orBw5Un!xBtUy0ck=s%w7!03K4O+3PqLKN54ksqz#e%H)igEeY8Ku%p6gidRmzSIM`g|OA&2@|1@Dffb*>DovB;JNa_SJRG!ukv*YX;!c!S-ZZ<p2}dV9u&UO@TE*+3sMZw)QgFMv0RlSJ#WqoP&>C8)4d<CF@$1SYG~Ef=esxa(PX6jEb5{W23s>p440Gw&&;Ze#@8`VvY3rL^rOgN?GquKm!&kwe?ArVO4Pch0`yej#j;yc74Tz4Jh=e@BFg|b1+lw!owK6Z}#c^VR+9jN%($E7`qE0%K*<77n5dl{TV>4{2>EV+kDsyR@<r|0qB~J?P`}Ryib|$zZAD-VIGb+<q7LMK|ochCh+U??aY#X((KQ@2#YZZhb<-R7yh@$!sZ7JKcca$i?6jiiyiaX0fy%K^+t-fR*0mHxbt~HG_&1iJp@+QY}XNbNX$?1ZG``bMJs)e_&<UpQeBDQf5ugzcamik*LvPpi9@R(6EX{{(7uVbX}?{Vvn=rs{U);uw(lL;&r7?2af)XnQ!l^iO{tP9<#e0K@d)ZmVy&hV)|<T=x@J3xO}cI@VOqqw{i&zUz4YpNffRzZDxRNZ4mJ2p6+<?VQV?I&8u57JD8^#o@VS(#K3c<&4Lc7mgUDmOT1(A8!SyhLjbqb{<{PAH`5!kq$OGfBvbK<~ynI(fsqdSVL{F8g<00Nxy#FZ(POWx7?v)FxJ{KQy=|LGagmf0W`|$DSch`pa_wdw&^NXz-2?dPgpxjoCqb${AbE8bbNjvmtL<riO=pnF4yeBl?<Cj!@ME}YQ<88|?xPFS0O+Pstaazbi4tT!XoSj9KkTWM{dT5AAa7~05^Ge%JV1o=gAVeAYbc%f;2Mx!qIoF3(Tbp}Q9G{6K?#z=S?BJR>nK&7+=)iui_<cX!qoRiugbXeh)MwA!Ngks_vPN@uu^ami&D!o>DnXjElTZMP2#KELAxM+r0t**pZ!W1AEgk*31$i$@;z4!W%hRg-DHk8GV_;=Up%gw+N|;zA3sFYuos@S-C*pRN^RgK99W#vR^?$B|F=P$(6Dk=x%h|#DRAIL3rv-m=IKB3gxK%H)|2>I~r%wFzTrOgmBqR&PPB5Y(;ZPqP7?h6Q(5wbl65cpr$3@;qbtq-+*U@%kmZM?|Wb@Im6drcQNnA_1;n=7<A7;BsBpgo?h~|!~2)RjsdmN3=`6^J4Q>DtYidU*Ygb4IF8muMA&fWJiaaVI!bo$UWf&h<d<Wyg5_!$F^)K%02qT$GdS&(jv66eBiGgAbFgTj-Wi%2UY_yh3n$li>}e>9j>PEt+)=tRWlOk^EHC256@)Mv1P@W$z#yPm1e#96lB%8%BL)sLa`k4p7C1uslSC`>npVwZQ0+stf=B&&TiEvHclnC|*m{aC$`5!5!Lv2culSM-<-L8BX>Vz`jXoo}B+2`okwwDQe$PX@M6I-H&QQ))>crPWT5T2hlJIYdUB;2`&$ILr#hn;JVKn~>8W*T)<ROPnensaOOioy9N1%TCjVC9`ta4qb7m1=k?e2KZE>2+v}c8(U$q8yM&~rx}u11?-YCwL77STyDtY$js5|v17R<J|Q_PW<^W18`eVCliLzc#Ob!Zj3{)D<6V+@Ou_HUBp#oTK}<n%C)9vm%_vD`t)zqrF`b2&R_tQ3Sa;cZ0?tg9r#Xk4`~y%HTTc!N1?8e4!C$UDXcb25LV8~@2(OgGZA85Z#MMQ!%W3g_q*TM&otbVwZHK`WJV9xN-KSNbXRU$@IVC$evn2^DAW5yID&a&zHG9yDOCMQns;k!2u{BsRC6&XjCZEb0o;%OJdhYz`v$%?X^ztic!zs5>e}0RD{b3NH&_mbn2bT)^nQiy*gJq*&9vQC~9?9H-e&F??ImKcGLbM;lPj9}y`z9KA;+@fFTV6#q>GY`=&!2b>?_NsbSU4U|gondY$$(Rwr2tI(40ZLSL8=ge#0irdMWrW?rIb<1n7b>~<4#|qlb~M$y1erfW1Ex$9nr^*%FRgcleKC;(v5-c&9=KMK9=b6F79G4GA*4xb^82?7hhto4LLzpV?JH&XT<c7o*>heqU@l}1u{i{<1WlB+4bU`G2STJ6r;^u@N&czNS`QflT@D<pDAOwC(7Thx|1)w_|mD9C(fRpKL69#PM_O%jTF*h9K`YLdS6np=5oS?C7XZP3iy<YOvg5AA6yUdj@3tZr}wwX@Zy8(zeFRUgskvCZA>etm2^KgG?rDyz$W8id0ytyWAz^#-{=Ao!R{m;oR3BdTQ>p~nPhl8rT^%NSy>UEvSMcCw|IC2D8*0_`)D8R6!nC*HHfhZEf+3in1o&u8_>ewtJ^!D-49J7WAmvEdeJNdP2^CG$ObgZjEFK1xmf*=3SUSkHd7kVS3RCae>y@OdA{3T5YQ>gH;F{dm?K2aqj*yJQ7`TiK~Ew&ad^Qlj!@i$W?ceK0V806DsVa$WOHRl`h#y#<jGF)H%B(ac&S4J6WZ8x_2v@LcDtnk0fmM8*m#Ug1c!Uij&PKWqv;s`vVA+n-Lx%<6L!AZiDPH$wwPBc!yEV?8o}7szi6%U;62C4GsE<^q-=jpv}KIDxo>8e&8LRP?EAL-WbdGQ|I^d(F!IfkORUP1(a({UXT{MIf{d^Q97{{y^t^C&EnqcP>cDM>6qNKPgtR@NtwyuEFr6fSm+V7+!qJC^3uGG-O3GB5(;5Y7%ij=yFjVbJxcw%3J0u*TjB~_YktY?$bNKj4;_q_&sK79D&hz3XI{4PG7oI<T;^Yf({CM&F>6h_5G$EH^$THr!4d;}@$rq*M3ki&M`0+Lwy}}8{yhJ-f6?1+3>n|qQ^cWr{zWzd$tlyz6-tB8>mPGsI_9b}oloLE*08Mu=s;$2~V}<^<E$IsA^D@|a9j$mTZ@|VoSpU!?Tkci%wJMX@`Q?o@ayKBSEAj2|m9w5U5?!aeKfKr5x-nS)D}4d>Xq>JYN^g~wzA)99m4k%5Ji|faX^TmyTNO-IuMfSN$||8E*Bb$X%w)0yEQHH~lMRXFWM>7$Se}9H{(?)v-IX%q=b>oGd4fvRm~U76^jNB3VM$Fod*=G*S32yM8<On@{S4Sqp1M?Rb}0-IV+CDckRJxvldwiKP<l{ld@j%qFt~piPuu2&@ku}{X-LoC#E`MSSVvn7#vD+~l4~ONradPpJj?EtJ3H%Fci-9e2OnHz5(vC-G#IgR{IuZY(OC+m(SHPLyb7BuW!bxb7o70RV);3E4+KYL{;HI8z1kdX{WN4;in_`Q4&qoIlx`lB4%+q(Y%N5$Wvcs%BdAj8KOs#D{u8P}lmCYOcE6fgdEhKM4mL5@Uzj&5k878xUx~G;)&tTe<I+i!J!8+SOkY{k%!?D9O?hsVxv{Y^=4qz(a;3n1@yV+gY$>4LUgQbtf5UsW-#z|pACEvF+D8YJ87f+H9_w73JaByV!rHTk`gKY~hF;MD!n->#B+C*bGd)>8u|_>yKhiihN~Ij4#y?#e9W572jkSN|@(w|Zy`hv<o$2{Y!SQIcD0h7{<&hi{X=xFCY2w|R4UxE`8Blh1&4VT}DjKJz-DuRh=wk@h#PupxhLt<}Oqz>HDl9$Y)+oaF0t<^tgGp!(RMkZcP<{PH4FVpSIALO<knEv}#|2h=IH%?6f_6WIgN=A{+QEfZqV`_I_F^Bftrw4v25TVlf2;Dakie!%q9HRWLLXS{l9bzTcMcqXcILQnJ6?MhUwrn^3^W7R{BaqH<JnC+Za8#K0xl7ESgUa(YKbz={fGyzxi(DW345>hdp21=>DIakQuHeAa7d%&u8M`%<y=E|TC9-eG|X)7bcw-5Qw?wR0_xFGLFFG%W1xnwa3DNzAXqD`QX8f&C@43h<JWtW$+P?JuO5G~#VY8;7xK+P_k`^`S>F-UVso9gsQf|(pKtD5`Q78~-}3#GwK%AeEW8Fei-eGOR4UK$W(NU-CTb*V9C&u7i$vvoM@lNoNMvSTJ78Bs<Eu*aq`*{X&>iXByIeHT5&|m<JyHH(#BUtHms-Y<+6oI!OVXb`Sx2~8`%co&?~>Qiy5%P6p?I|x9LOEd%nF<#R#p^_6{GLDOV3%g30`oJR#|y$g4h9!71K1#Gc@!r)NHL}Zv=P85%=zXZ%&6ZO5!mU^@I!xGOx;JeSr460~N)oOku|jXK?wz2(d2W4(5}q4jo}yVN&UJsx8%)<c7<ngOUadW2n*lbUO{mX*{C!>=`F#OEyt6`t=uM@V|)#Qme508apZBixQ+qxBn8P!lMt66}gPvz5n>$>*y~(c<Wc<+c<c4Yv<!H3p?ANl7DXD*+bZy<DPZ>6ZaP9`(!zhW6h{gKrHYF<Q_#aW<>WsG=Fd-*$>{jwDSoz0h;y+If&d<ULa_ysA3&kVU11rVnHIv2xFY9t~7U%PY~=e5p;1+6Q{plh{W$E;u~ADX|y_{PxQJp$<vg;iFwfz@I{I5j^C%Njegwq!il6OLpnAbod#Da*TGVmvwLd{bxse@CTxc6IC0vZw$t%#T%tUiYJ^6fM(qRpFN6rNL)dovHB>bP=wEuqXb>U=!0Del{rrg^y>wn>BuG6@D!Q!*;T#bGsOLLH1e42MkgBIy_v<@(FkWxMKCivdsn+^-1cOGikJe(=8w}Ypr{ZSYK_@%iHmRWyTa?B?aQMjyX1dp2?ABuIJtm_#%JfuiRp(cFP4j}nx-@$|5L5I!()Ae3<$AN*U$L7u8@B{GH5!#t2;p*OvFD_-LWI~2VrWV0jgTp~RMiRs5%x#-(j7t!w-gz;DDmv!^6{ve#!7VoF9W;Xlp_h$DKx^qk&*I|bYB<6ipI5Ym6wU6<SFSUtU|l!b%H(+(lF8(hv#FQ*=l#?R1<-v@shgJjT_C2k%l_-6vaY52BTEP6zO=A7`tBFg*oMvE>vp~$r#E0r8dLyCBMU}MFpVxtTD8?$l}5Ugi_>t3<g6C3Bq!^oeU@ZeL^~UyiM-H3cnQg&JV62&^>zOf5adupM4Iphvf&n^P7KD7z-5a$~YO8mB%`k^ZtE=2*Im#k8u=H_h+GV(A}6IjNZGvyYY~mpb<@!JP_RxQ{ouK2Z}Ttt%(FE{XgV!kx*9=lX`((vjl1w%^+!|i!AoLD_E#Mnv9(bGmf64E6nlSx_D^3L%wfyQHM~GDw*{*Op57M3zT)u3r1c$`|AIG`sDfP)Bojsl26fcK<K<~#Gr8YI<vmA`;Uf;6Su02L@%P@B`^ek{P1W-3jDXd*mqY6#c|`MnP?xbpWNn|k50v<W25kwPLo-+TA&$4qCU>@8icIa3h^QfCg&;KOLXSP&$TZ~2pCGDzGTHiDUF54Lj1=v#)j|R>bw-oC77dlyAz#x!Bn8Kk(O?nywM`d{numgY~!f!S)Q{;Ms3g8lAayAFq&nQhtJ^&+4sl`8qJE!rDs4sx1FMoj*e=t?D2_Xhi4RrB6i0?+nlyBKETe^J6^6kFCzV?3gOV(Ndw=r*oc&WWoBl(L(<}j>f!2<W7^Gpw1DR!&lz{LbdgCBhi&hhjYQD9R&|MlLP1Q`S2XzE0#emsm*(R6&NP=6sY3tPLcsvS8dqtzBFyOPqUFl+EE+&%6rJp|?F1hmYm7GH3@7+w)tQOLF*T#5qZ4uUNZJWr4cKAjm+xg)Zw!P#x%BuU#WEobH#S(<dFKuuC(u2LfJN{Svvco;|9mM(Mqb3JOpX{6k_fxj+O^WUZBVO0wiv%in`&Ty@HAwCf3n}5A2|odsU+;8K^PQ!3k7GSq45-w%_RXQ!%a@Xw@9K-)8^1wEq6W9t71T4C)&&7yU*s0ebyZ@d>Id#_syn)>cFKK1S8{?I}&E1a0PyHR>Nc)g7VA|Z+LQ72vcwJR#=J=g&@935*2Lfn0{ktvYMFr-EOgB%#cL*DP*t>E9xs*+!mG`+NJgSn)U0IsIB1$-_!b_JT`a^$3_pk-_RMBe7e}7e&R?tHla_MDD6gPNa&60x=w6evU5;c_6I5h$1v4nObs6r^atn4#a?tqaq2fO3+@eBiV$QeqQbCDhKh`jG<cDb+6Fi8DtJiK6DXEkuYuqEq+9LSa)bHm(0j@D$l)|_=2}ipjQ)_(b@+mPACksw5Fy!WWNaztfi%*?XUa?rVW&D9r*AThu`{}4F_9$9`Iaq_V#$#vmf=N~5OFM=!2gr4YI&5#lpu;NQ8yDnA0Vk$BjrEOk3^n`seEp(+5sY@-^Ewj^k16{t%1XQDW^gNb9bZ&tX#hmV+#8n8NS#rDDb57hEA%^o9<%EeO8A_tK7J?sE=;Y=xL1PIZcsy6ODE^(32FwJ#lE`t|ww7S_^oO?2u%dBg5DCl}Uh?Tjfk~j0}@pRm7AhiSXpdx0z|lFAzQV2vOZss}i^@=%f)M67kkdKwh4pR{i8$bH3iia5px-jQYdSP_YEuRWKvR#}Aja0Oqd#<mqQ-5eipR=Nu+j0M~PloD#UhXn6F9785}<Bx|Nq-FByEa~F1J;9)dnG@zKdX*hAkPGqypfk(J%{|x_Yqu1l!ixE?+3(a{1Iw$mqDS?KlFwAxFIgpl;2fbl}wj)VvsY>l6Pu3EJSW!tfpvGt0^f8YQs9DFOeiM#lb}F8f5+1PZdl;><E2p8wA+Z}O8q=cE$Je<W%Umm98maPfid1CLCqsg6djYNbwT2N&XbSX=SUV*)9d-m$rp`uL>%^R<K~km&8gyXo7d^d`I9gUauZK!O%R;eL?ew7OmTJ*}KH$6QnU%h1Us){~gvr-R-H1-hqRw<05d@@kxw^6Q?iEtPZ-dlXF6_SjIf$MJBA~()lK5BH-MF#)=B7^-1Psk||MC4xMs1C%J=0u<5(sDF28CTqE9;7w!B>##CnfevDyvA6?s({P45_I3r7%&;<0#`J52Q_sW?LznpE^*i@POpvSF8b5vYl!x*4ja|62-_Dx($lrtbswIN{vW{YB_XfD{}DW{bsxP9L~gxuab}v;~jJm?vbX1X$&#YyRnL9cMfY!^#s{bFP>&o5nd=HdW!*aC_5HK6pTDO)JmOV4nz`rKv)UCWS|{_Od{4xMP@2XIK9I~uqNI%lq^co3@3AT5=%T2A%%mqTN6?3*5)jy5*!MAmFX?Qw$ollv78A$^!kaDK)MCJzPp<$I~6j3QSLb-Q#E#j#xE+MCb}1~0aQ!55hacH$QRl)fcz}6f)J}sIP}s}gMJba75i?YRWgCaFuIe<La)yC$*-Yb6f_yz%tkembd6};+)_I5#AuTQkR#%dG42$!mF$!JCb?d`(5%-%d?39k@nSK3z1UZSVQ2XNsC)PBxT-5(^#A@86=me^+VQqfNwP5##Tmvp4I{h_-6JV#)F??MxtdayPL*WYQPjhL!ZFx6*a3q8+igx9a1y6m7y<Tar_UIC6#jIT#=RfmuK8Gxxz^fMvPqwFuM=!(@3q!m&$;IFH<`bn#F-9z-GhsZqSqZ;%$(k%gsTVfO#XxM7heB$@az~!(JesWBWG!6D7?+-Ih5!&{)r+ey%O|1vPI_1Sz)GT>hMH1eZ;v?`Ch1m10ObSWW<~r^L9-sK|3!idOL9sAhA?2ma2F~UHr9PtFtOdLyx0HnV?%VnZF5<IJGbOfWF&;JiwC(bvWhBxr|prxF&)2<MG!V0;<@#$Sv>LQlpb1zYgE~|JJ5FHEcf~Qu`4>m<)<UX)4^EJsy||Ax`(RuhdIQq($3mp|M(Tx&j5nP9Z!qc+`G&b$s>oDuS~9_6uXVDGt8Aa{t?VhzYF3fuBE#(Ue!NqaTEuDjBw)XS?y5w!R@j_AqrZlxa@X4UC7c(Vp*s_OqO<tu7uslBAV`lVE9>Apb!cwwuh&i^PKhWJAX0)CUeMCa<+I^<`m0=VlylW4fN7{NmtGmJj}9q41NZXMXbB%uh~if;6}B;>$1m{mVz6t37}8x#OGm*MB(v@`-0&cz%--a=zA14$#DAL7y$39Z6i~t+48_SvP0RR82pY1~c2K$Kll5_0}$YCZ(p5U%Jcn)f)8#ERmS>2-<;fz<=YlnkinZrD1eT7bGdTc8W>m{?6Hhd)IznO_<^LqA*l9i;IcO_IP_6lLy?mgxvA<E9gZ0*46vB@7WXz8>UyPH*g)+YMTIdN~zoWZ|)*o|5+D+{LPz#%UcrE*JzpvV;l6}Z~s={G+(=@eunq7J!c9VYVJ1GS_ZzS1tspQ?q1yn_+ZFDg$4v`KK*J}^{O!V{XGBy$8gt+kUbG}bUXin3i#jdu%&^J=xy!`tZH$cg?eunpyfr@7s%^^;M=No1jt5x;TLBIpI*SvYjvQffg#b1sJ4=3SIO@r6`sLv*ped&KG*2=>PrnEhwJrj8x&u-CligCjj{E-1I*@KTB~;#G&<g*BHv!xK;G~0rWl-%<9d5S237Tpqzc;8X3xV{jFBd5r=q9LHtlrS;?!HVdkik0Q`4PfkbMd7mUfm<b`@i?Fu8B5Xs+;dv3gUfMZEMuA<xhuwX<rgeS8nn7LXaHFgSMw<U-oIq}4^oFU1aj_boYJQd-BYy$|0JaMxsSR$HH}Cfq^M1xR@cfaid&&qfDI8~}kkS1-WxN>E2_H5~Ap=!OcUUZkaA{O!R<e>LV5N6vO4xB|2yaCzg9+VfZT-o0bCF*dKx=+(c%;e!Mzmm$e&ah=k8p;71VIg@bXt#f$HacSUCXmDg~l+uvy>TFs4cY((A|Ba^ieeKMkj-je0?<?9w^#%1=k9v`xy!QWE?_~+0aU_|<26KpaMVBT|b;QUiW%Ej2Owe72t6DKcgK|8Y;&q1AAg&FLA;K8oomSx~!M4cxIod?P%c^?F=3(jeo&_{v;TZWl9(=i6NeEfrh1f7D(J12*M1MKZ8Jr!hS~XjNbi&>iK(iR~vMBdLH!8)1HeQld$oS#d&lB9+&$G1=Jcvk*mu9Lc?o)uw=3*~s4?LsS%B;DPikxummg=qEI+R6AC)$A;PP->gHWyc+s;fqW7Kqb@b`FAfF)gY3P1|Tbx-|IB*&>33eE03@WC{S3{eQWo*dWt!x63Q_W|syA^`wc%X@%~%U2|E8h8m~QsSAi_E9@BDH!mK;BSQBlU3To~<F|z<ci=u#Z`B}FLy2}7IfQ?42^Y)Nb?M3aC09n36#T{0jL`VoPQhQe1-lI@NNEjpk)Lr9P=eFPb!I*II49K5x%Pf`h)cWfELbJT(t$%1i-~GgT1_*^tuOIACVwBN4*c0;vAX2xN|hZi0;s>eHMn*w;$e{dth9eO1L%|Bo$$i{?pxL7;LG1YxZU36zld?2?5x)S<+W8e3g-;_y0*eV)i^ubH}*a_2N^8hy-|RiG*@@Q(fHjPb{k+zEyXjmdrGpZrk+*=&Ux8bfu5{`hp3Wno&)0#NtV)uos}{GwUjNkP0Umzh=|l5<+9quGtf4gqZ=#rZXLW00fM-#<ifQ^P_vHUm}Sm`Nh%r=fa%TnDnXY@X#ZFTR3~S+4*4~ASLfGOCBl?D5zs~cYTd&*by_9Qp|YlX6ktq4wM32aDA8DgrnIvD08VYfcQdzPl#ZtOczsUE@vn5i8CzNv6lrYLoRW@C(mU~y8=Of9FsFXD^fzzbzq2bTi_A#P4ktPnf?>&h7Ua8c$u(YWZ>Dp1n3$qJyX%!m7rD5{Av1ad!hT%e6J~$Dy2I%y3;mrhF`cJ&_5~SdZG{q5<H6u!u6LxSSe}0%pCcpM`o#jV*SViDLwLEeNJ+RKIR7@r`gjSpe?+Hob$O*K#YCdRitXb?`ScAVcrYQ~rPy6Jj`OuP$g@gNHc^@&2&1lLQwd36Na9c_(!an17zVFGibA%kBDO2DeE7nOYi>#?H}kpr93ZN~Or@Jj-oY+;=PH5xR@W~L*;JYx&rE(#4r|44WCee#QMS=LnEj773l~Kjj=KjPF_Q!!PL8R&L}deMEGlE+61vjMe_d0r9MNUe4bH;XkIHT%zi9M)xPjai^8|NaF~dEFN@m}AdE4RL(5&tH58-b@OImX?gTJk{l}!42QC1kHF_9VUai=_ZF8P;Eu%5A)JO?{P-GHDGqGSZA1|UqBaKh>AB{`;TgSHKlcHWwqV|d+(ns!7f_uBOd@dIdghg|WabiU-01?HJ2Ar=iY1fai@`os&0V?BNvuuSW%XVq$H^S^%oqT)N+XxVw;#pBP{PQ38y%g2t_o`2z$XO12B6ri3@6fG6I*`Mj5GINb=vg73V{z#(d1--FNV9psOnJsoZziPCTj946!ny{%FE?KRXYPgYNq&X`$`94oFx)OS5x4-mp(vFhuRD(jNf9sAWXmraPUd>O%jpD$o-B$4>_18G$V}Wphmhp(E?}KA&>UJ3UBLYPS?x@x2HH_D0|NNivi=L`l_8hD5;_$e^)ymUPA3idX9h#gNr7RMvXkQ+sm)5c@T!y^8K8(RkIE8k^g@*Dlu!N}&-u>GblI&m!8T7Aq_ul>*pdo;*e&ZItnpBLf$HFC)OG#%UPYzJSY);caxfC@;K{)ug0kE!ti%1P8jnl1&LAhVTl&rguzH|pX1TLxXf%@m(;O@4&Q(V84(SFa?AA_yW-ppbx3O<6v>&G4)D3|iRc_OYt=4*J+aIW$k1l$m-8Dr7#USMdAzjLH;t#wi?SML@9-Sdk#g3I5^^_W6<@AA#m26BkNF18&AJ%nl1YrzayOi(yvSfP{ko{1jJ62}EH36OyF_Hn5=xe?nw<Eoi><O7<o*V7JcSK<4!ANVGV;@~=nv4xGJufFp13omcF9^d2~Se6~7hmAH^F_P5gCvl$#u3RzzfL!QYKWLrC89n5pLkdzpUy<(LrY7}6*K(b!u}EZQ(&#3n7UHw4D2n(@v{hj!4c3}{pc7BA$P-wWA2SD9bWpu0KFr!kF3K#B>#C3b7mk}cGI&%!HnYj-Ci4Oy78e&w3x^{C5RHlY^i*93Ks;KXu1`$tCjcVsDmO8;aCmNdF%~j0e6w=cf(blx*I?MzNlf}qVEswf$kWGLYUCt|b$sBg0xOSx+HlZ-cmOR{w-Qihz*1hUp@RbQZrbasysUWH?wOkY-En)9E>qgiQ+tc`8uOj@LNC_%LH@9{^4l0z?_LQaTJ7aySZ2zmJGgP_`?H^O=5NYTN`|{g-cC1uNC_>AYie3Jpid2Fxw)!mlm|1~(iHCUcoc4}2AEE@+W1OmrI_$;taaDgtazREOjfhrl5svc%$T)Mq>lUcQ#B$QiWe8#Py;L4sm-W1`)C)_h=F3LU2RnJ=xicP&HO>&;1<-&n&MMiaN>(*M8Z1ctOF_}^<qdJ6RtkR@@!!s52~6#gnsvi$!vXvU>}r-?!HFN((nH|_~;yEA})gLe*QXWN<ZlT=_VMQ``?@$eD-B34M}JgLuJ-B#>e8VLt;FbcZKft@;MWJ1RdqBxH>4{LTlD0GZ|S<m+P@%(Y#mH?64?+@#Md1WZ|}rEoKC3QSTi08%i`*oJG61UT<=cd^V5nEj3!sT!G#HoRGpJM<p8g9koaEk;iznuXYEY?TA%H%l7+sjC$(BeJzU)D;r$94%(#tyBCd$OHq!i7gCpK2rhL0D?zTDPWm_Jw9qNc8icv`caizAq{JohSOM>I7k3#!{FEU6dZYa!MfgMXJ>B~*Hbs_D+u$k-_&OlxJU*36&2+Kys5TCi;w0&ZZmiLpYSe~`-W~q-(RORH;eRM@j{N9{5bo8k?~nY8ZRP=*!R4HJ@cRSzlHXozIVa>>gG)i1Qi4^~oXgs|r;m^S{P`FD@%h?`SD(ZH_P>Amg;!rZflwLL3VGzc-d0OqBix`Q1Htpx@tRJAQI8<$sF_Ma&l2rBEip3$Rc#v6HN6jlVVaes)i|Z(sw$XM&`g%hL`_AgD(Il;{GWP?Zv}7fUa`q;h77=<MwC>lNy-rnPS1c{<n(35qAFfVz)L)-X81FLoatYnmKq$yB<RqvrjHpxA|y3k^ulNuwKj;PAutqK7|>=-$pyu*L3$?xR2#J6xZI0*UN-YgU?nrl5$FAtZsSz5v({sa0|Rz1cIMZ564`k+QUJp>H0*~HJLEM3CaHJ>PVNOV@+Q>-dPAWDirG)Ho(FQR2Qj*n9-I+tkr9nkY`VMKfCqm4jU>8b(^>YNid03Yr|XG<9Olia_$hV9T8)LJ#)468M%#|wt&41eDr``f(V4OTZ+F;hi#}S|(B0ZB6n<SOXcqkAt^V&XgbtF%FA~ZoX5JB3ls=pIs600MClY%#H#K><)Cfhs#1PA#6!2I^#P_=A5}?gLTXS_af4x9k0eW_ddQ{5+h#p~disEIL)uA=Q@*-!B;S2*CJo>SfwO{?J)#!~?H#x^BpxS+NK?!<*d{;~e8xXs!Cyc8k)yEG{Oc+t}a)0M+GEAx9-V(!<3QoCMb&LzaL&t~Vr$sGEONcyvnys#_w6sdyJQQk1Inlnh(e({0+ZZn4GL}jz)OP)v{G=t_hB`R)_G-D(j2;FUMzLKkmxz^O5Ot)>DOlez#+q*k#I%RPlaa#MuG>vhdMe(u@QE^or{jh39F!6d<@7;_i=K!dN?FoKlMz)<17_hAt#YwV>}@a8pZ-5iANNHW<sc5l2f?`woPv1x!Xd}9Z=g0FBZOqO#G;7^Hje?1pokx+HQ`6U`BXHYmrRZ*DES1q1k)5Cib(||#WY1G4^Pca&nMy(ssl#BOc?Kq6dKd*De6pNL;NvtEHpi~(NIte>V$*Py0+kYy8q=aP)@p@B)CU#S8-W#@6wkRIa_IIkX*a3DS>|1WJGi($>}%KU-CvrLG$VbM==-SrijLY#DZz2XdHtpTd>E$ox$Xu0rT(uoi_@cTW0Uv?%str(2YjD1K&8U2(;7`1N=QAdWy+9pbS(ds<Y%uq@g1y4BckF2HZ#O!K|d55g<bdOF9%}2tuPpT#xkcYPMIq9gAa;<AC8fB^%^^a%R(j{^V-<-M20og{Rk5!9ss$M@_D37BoGe(YbW7K#suocP<&HmA%VX?%z49njl|FioS(_gMYbKsF3cp3LYL6?d=RfEbn7_D#sz;@xQ-{aAz0{^Tq}BF+|{e`~AUXR8Xl_`kz~e=vkbJ5kXN{Mi_8&EY9dO3z;Am+u3S!MVmC^j_QG{EF`XTO1ggRR`;BR%Vmtz*q-sJ%@XPL&YEsFQsJ*|v-|Re^}S#-$Q=gfxqo|$LLu-VtM&Qqb^+TMKi%q`hKBG5f|jH9f{+haA+Ni+8+efeR1#n$eR{EfZQJoS>+gKfKYJnY^hta-$T@9l=aqsmFbl52xqlBG=Es`!spa&I@N;(IeM7wCm~p!N(%*x?4dH9-3W#3*AMH4s0=RrQ9k&(fJGa&U!!D{bovo^N>Rd~>fT)&3?ic)BKwOXE@Hnr1%HovXaEw6fC)EWIF#*lbEgW80oZT!q^=2^h#fG-x98skYD<Vae56*Sej4ul_(p2NIhHAr?0Nh?ei%)gd=2{IueL5TVp@5H-V6zLkxrI`gKOf%4`IhU}5~AqD-9`pm*Z1DK3Lb3UIgEoi1jA#woANYAx@>Gnxs@C+*}%WV_i+)CA$RZDvrO(%>=Bik!CL<mnmE_ZL^=hXb|-JX3my#mYFSJ+j=c=&Hz_KQY}vJAPal2$`Qy)SDnV-z!B-xy7fyB?i{&w0;?<X*-5h&j@a0y2>mnZP&)^bKeSZ9r`V+_!*n-y9i)~em<2ELz8SRT*RcDKOJ<MCmmdJ-A2}NQ#Rn&%^E6mSqW=c~*3{_*~XmCqHW=Z?RmL?b{l)PR!5P|?H%rybto)KqRb=EK?bmX?vk0WDapl@#|Hpw$#Jy=h>fDb}<n-MO1Sjh9(6JWto&c)(cZ?&7wQ1cc1Ck&<m<M8R!=7pe|z(`goPw8nJ1_OpMb_+z|0qw|6Kn!%Mj4k4u>Ve8>+pv31X&SJ3^k+Mr{)l|!sNR0v7{PHUHZAy1Wu`Py9R}A!%i^5uz(8%}pIq|dd&VHS^%U9<If#AC-RU2d<FtGq;}$RW<L2YcL5`b`m?ctm3cgP}=SD{3X?>i{AYQDWY_!Wpdk4;hV46@{etD(1f;u@&yjR1=n1XK+ekvw12Aagi6+gz>+)*ehNnLylE<=%S_-JE!^R+e<QooTC=4JuNtP<>0cQ?%)VkXB5luvmJM<*)C7avXpuaF(W(A4aY)$51nCX+DcIb1dZfSB=znrN>vmnRGIBo*=_PT$-vR0R7hcxD-qs@==Oi4z&*pYK4|@K@okC*nb(Zh~%P$%AgxpaJXnXgBRRA*m1xhM?r=9O$t-STxOF=*S}NqZdh$HgHO`<#-$Dj7VQVJ{mgdUvIwN4ZJDQae+k+M`Hov>-Ebha$IAd1nma*i04rV55B!Qc>4m%Gq?Ud65QgB&p3>+-9mfb@-+o_u#^~VL;!n?b23xZKe_P&FLBU;DIp!ob4Qt&3alpI2pr`$A$o&KV>CVo@NXG$?fU(@7t~h%FD?sTKh-Eh!)nEz^k8V+ZW9<CW&PwuidWMUE~`JK2Hjl)T#^R0;n&5rk#$~1L=RgW2o%`_xfUVh!Yj`cTCF5JohKQDOQ#U>3sv+YT0C<MI8FCcpNGx{OAP7KDCfo$Eq4b$vyKQh7|hg+>~_|PU|>TSEhS>VioCoZp5xegCE52s-zn%Qb_gHa9^AMDLadIfLLT(u_CRfs%Ukf;0MX09?I1?Qk#H=wyCwUPcR|ESUbG2<+Zo+T4ii8V?@^0fH{YQtGJ<pxe%1yD*b^j7`{+L{xrWSl@qo!PFxpqxbUmE35Fb;gk{FUD!+5Ia0$4^}*uA46hpEKUm9^E{{913dv+RCWy{K^nhzn#0HyLBHKB5(|=GMnhGn1^qc&fNJzmwrvs73qVoZZ{nVZUbxp$11aby8F<`rE~SFqBzDo57|v3cMe-XJJmuQRi6Z<A%7%Iy2<B5M;ITOAy&Yp-f=U0bv=QJYQ%1cQ!;h2_4E70|3@S@uwS3-i6I{c2=@dBD%g{^pdI`Y7|o$sJ9aEAsNqAW5IE0G81i7GsvAfWr?MbWHe7t-rvSln>iX(#LXd9Izx=?<S+|PkcFLgIIa<i!KvaAOyf&HF`q7x-}w*x#}6GX47UGObzXy|5XJ%^<m`NK|9{<7Lj!_tjXVauI&_wTE}1!$`Itv;SrpyY+P=J`BM*CPi;K<E<E_p*c+!;1&ZY^SDeKu>22v=2NAeDjh#K%m(b`70tSAfSheq3Z5$ck~lAkM*@PsVlVM>MV;;8ZaM9HB~+>>&=C(T9bOgJ9+!_Z7)E{f4v%zFmpi4^d~jY!WoQ{!&Q&@$k3>#RN}AK(^zu&fj>{Xg9VwKPQ3ZrwmOSs*!qBj_$Mn(BaOg|X-e=ucw1i?+5qJN<Y6fUGITkwEu?a9t&hsX{tj*Vbns5C>8{`eFB6NQgUs`iEmFg$PA*`e8ge0zLc=CSJF@0--<9isEfdx-%JzNu7v*WHq}#=x*2_C6D3PGZ`z8>YGTMrhcoFDMC>s;2+u=PM-DPTupf}Ck|SX|BeW@i%x|+)aqo}H~|9`iEhZBCM>N3cvdGpn2cr*5R~_K+kJ600`Sjv0Vb4i^>tZ%)`6_)kXds2$zAc+&kVS127=9V@pM+rgSvM7$8vuWVTAe7bC=`pEpKB7K8;iyAAcZJBxJDF2X(k%*^RDYZpk(3xkN6{wkLOp-5X|164XlSXf9n0F?*bmZQpdPlSrS2BuI&b7WnjEViYrWwfAr`&6pD>bO|?@+8e9`tnA(_82I6E^FlpDQbg8jEY;`Flo7H~KP=Y8F`*(Jx|SMk6S(tUnO@gUDNcW_-m2L*aLWaI*}j%6!M?#16z`#K8sn0IoQR?{S;1gkY%Faa+?Z#8i=~VJgUx5t0|{PTjxQj}#DWPDAJI395{p6qVRaql0IwmqORx*BKiqU0ztQJ=<z5G3v5Ew9ycBdC{n(evWp$__I!oiOV%|s!>FOm_G)gQ*l5gwjr)gJTV_$CU);zeSWbFf`H09Uo_a_d`jQUC$3mybHP8T%Wz%L4LAoIQOwk0XnZoSM1xQ?a+PP1af4X7+S-PiPUAJXk_FNAwA<Z#IJFP@z3O4dZ^=?Q7#>1S)J&6B%>!gOg+39<$|fzM9BftK?<U)oUu{0|b-L+O7yD!~6RQJwlpYPuR#E_&#u)J;Xo)Hj(bX>WT*pmg!v?M^|6d?2JFl?>5PcxptN3}pzaTVHQlFQtt<1;IWvN}u>R;19|K!a)`@MIw3-r=M56^Y4(@y?t@;)*HZG13al>y1%*uZ`guNxI)+O7<z~qzzu=b15kw2(|YJAKb8&&wlz?1gwCnC-1q|{nmU7Ly{3<A>g}MAcMjJ#7wUkKNFr(#FqR!i3R;B}v@cG)_<(rxNWv}nO5c6xt*kNIZtqYXZ1@{ot5cIlAjQSt{8hadzPL8{=877}TQi8}X;M`ee|9L%3ctkI-j8;1PhH;XpI000lM6QQTk+M$R4IadK#|VL@{O8>;;WBJwJ^b>SE{p|4akeLGdBVKQ0oE8V?%K+?C1@MH(uh8=-I>1=%}7W4c@3E%YoYVXsLs>+q-;|=RrF;g6WQOlOtNy-8+L1AQj)){`DIOhV@$|!xCC5q)^?^-`iwQ4RT)@T>EUGj)UMf5Qz8Ft%x$v%!E+>gZWQALo1*j{7KBJJ#73`%OAbKcSV}vu5@98YHc!-D}_Vo^`nWI)-y8=@W!cTn7-T+I7!mEk2(5}E`lp2fh)Oz_3>ddx5~tQxzPZs$k9`hP=*XFayCUtOF%Fh#%sEp8HwEIil8id&o{=h!Whv;`ck?{9Hw=I<)VX+!5RAQ;BF)o{<XGl_4*b<XwV7zr8;Ft)qhWZfA(`i5d}ruS>{2Rjg{YmRJ$Z7-T#j}5kV<nTRoO^S?vsnMQMY6qt*OXBR0_^nWUT*G>2U8KW{QA5v06v6iZ*<{Qm9VZOk!KulO(Ejk%-al#V3=bsmu{FcwgUi&@0uD3C(jKsDcKE3N?isoIKN?Qsg{ndoSN<EH1@fR&$L#`aqY5<=`oR1}&D%9P+n=Pxa(@hKA6u7{529OI{#WESx%i=30eO^Al!E>>Zmpi4<}CB%RN@c6a4VmGP0_Sz#eKm9Lbk3aG2D(ZUFB0*D|g$-(d?2O`}#<H=oR7qp}sMi1|mIgnD+ZtTl-CWCdU|>1LQ`lKmOZ7lHcweQUVFw1cw}BTjWQdjALjZ*_D98{iR~>E){gSG|>gU@28N;lm6aO*Vi?z*L6nW!$R0smigXRQu%!4$Rqh&|gCE#iNvw+K@6=%pN1)|+TN6DFjRe7p2zXmypd&w*##yx~dsu(g#7_9}L!+aX*U(e;qwPJ-Ls9KI*qaAAbPN+RN!lvbH6|380sJBO$nurscru#8`MReENqJn*mucuf*cixmd)h$xZXv0v39TT|}(n?`adPsFm|F{1Nj{5Hd%%#!Rusv#=2!`X|ug=%M-SM(Ohzl>t1<8!e1#M&iIdZK&S?>J>5&cCvoRV;c1XEGGGy@73D+tdMNOD8eF4`8qOZ@#9Y7yYC;r97JdXE{-9RZb`?}kgd&X$uH6GCp+am_P7L~=L7wvo@;@5B*7*@9Up`i{`3j@7O#;QX8>Lmg(UcaCdUu~({##vXH^af4hSR_TMm7h8}RqW_*^^UmJ@?hDwrTs(Lg1tXB*?}U&vNF+VFbR3SP+DlI<*<yaR!+t(lk`rWOy~zp5k|@;=^aTibE$Zq%4Y>yHS<p*o07)j_@Nkl<zd`HmGsRU)q)ZBL4Q2eWT4uWNLA<%WO9>Nr_JCK-i)I2!^^V4`p>66KE*v~!j7g*2I&J~7MiMzOdVj1ljdpLX+o*vq38-7q)24u@Qho--+{~G2It#ReWiC*utrwxG3~dIiV1oykjix{$mFH;e7h&MPK#7Fesw<y?hb>-w6r%T6;-f@Q>x#5A=WB)sWNOXhgwM>nMX)#eWvMD1b{3<l8Jtu1mY_1U<APYEs0ntVTVFa3NNUGVnNWcS{3ta__-K5&x!gcE=yd#Kz4vOjrSDYO!E58I9SawmYR`so#nkoIo9ZAG9rhqg=qzwbzcttb!8g|M1L+LCAn4c^yPXwvyK4tpcOadWA!Fcp2d|SOKMrGm$bnVe`NPlqzC0BApwl0bt3SzBz6?ZKet<&(y^`jf8>_@OgAv~*)&^|~ISFbMJqUmip8mmegJ|L&8-t7x6wl2gE%LCsS!A4?tTjr$$$?sK02{t`6NHbSY%a)@;pz?sY`16Y4*m?jD4TS1@MpOU>HVI=<gd=XqKF`a9%K&g3r(z+<(EaP(9AzH8|&1Hc&EqVMd8sP<kC^sdzdg!?b_!!DJ@5*M6-#bjNj8K_Vj00SG78kS)b1GN_~FSeFV5VC!0$rTM)N}Xct4!JXDJoAyj`OK<LydL_m>xBaCp&NukRO+)BL#sRX=)@qg<)=galeMa~T!<S=p0mz%CWcE)t?>T|vFORv=DWXP%W7Ng6WziPbLX*K816koDGj~_q1QYVNK_vteT0KX7#Ne1gqPE8m~7)0Bbs{S5xs=L98bM;<xzWkEuwEDdvgKVJyJ;wp4y#w-g$@i6TyQe;_CPIl6-A=2;Euc4zVq3ra7WE(RC>D}ZWV>OTC^p#6bS30Fy^l->e~;c{8Yob;_y6=8#hyCt*B4Gf?A(I$g}VHLE|LEY9+N4km8A#>Kxr7R4DNo62mor70fH;FxY%s87KFVL+^XC#>F+OHXA4z9qrS`n%@$#~P)SC%K%yE3{_d=2aHcr|UkY(#Fj5ngWD|rej<Q?EskHj<Z6z5btjs3W-|*VVZB!S$SxbmQF0FZP{$x%`Q!a~d6Gz=!0i`kbQ0h-Bs*Yl1)^U&5Ps1KptEFzfsmY09O_p4g_xOBc)8%!XN9TBO_$eiXPW`v*VuF{wxL`OHE=q#C9_Txu7znYdpB41>7rqvt_-~1|<=RGG1wVvv+ZaEKVxlgnWK#V%<zp<#0Q{u`I$xR^s*<qOm}24dW<xdG3-KK#Tq8h3bOUfmXmqeUN{3<NczzL{9}8^1lG<U_P>Hr)9=b_Xx2lz;YGiuwUABY^4Qm4god&S($ptML!!3xSyR3RCtoI=0{FN*FKMG2Q0T%nKEtH?mU%}jngY&o4Os}+{a8rkna|4=W<8L{uJD)Ao&mgziURws=ghuhHqrW(j`X>)(OU>q_H&Zr2aYZ#$jeQbdsOeg1g{MNjO4TCG|8z2y@7L++0p~8kY{%4*5_Du*l2QJcNQzu7<8RSVCp3FAije;|o>8#YCaKz7YM|Ma*CTAnJO_TW(^^|@>(g3Nb%GPC7sB2Voa$Mw?e7b8Ss{84*aLUb1r*ntpkSbH+H{EK!Z&vNpZ~>rK&q=of>-Dd`A!-9IFFw&?;)SEb@DNf)jke!C`VC<2S{=~9qorYiDmd<HXMV#IN^2X5TAh3EI=n=YsbCGR$Ong(iF3va@>`rY$02znxPzn?34K6mCWI<>j4ag=rJT~TTvU}#kJnaCrwHcG?h^2Nr~~b;xW{+V#be`Fu?~Z14d1}7tLvA#A!61v}38f#8GnUGd11g;*z71f;V_?LT@lz+N>BWDhwvFmsZD*DptS!Y-4dXI1%B#RNQvAF3-b_g0}B|^fuaj@0tXua6%kq2S$Y4IIAYAA#WRO)!Y0CU`fH3HO9~|?8I!e1ZVG=Z;)U`vd3WioFW?UeGIM{pWn(5RO`ykjGcBsDWkZ<;^3Wo3^8>7>s#tNO0kdn#z^u8s1rAO9f?C)B>nfl?0<#;DcXj1mPrZN#QWQq?(ckzIySsE(H>0h2K_JIacu$Ij2p#Ds8I!m3a38mnq2D2J)KOJ@T$pAiD1cGM5R1T3}-r$%;H^`^_oA~Y%R>!yAUwjTP-Wea;{T6_VhE)K6UKq%g1Za9zF3&?S&U#dFF-ZPsq7-H%R}Ba~Lx54%2v@&{MRXGrf;em6-znfD!AIoQ;Sx_*np27KT+6+4;G@^T)yYt0`_(ePz#3{xqrtz93$&ib|kW_xZW)!eLGB!Q+Gddp`N&LrtQ0^yo;K18LYyK~mOD;JUcO2|ok^pw{WfsD?lb-r*s~%k!aXdiYM?U;2Y44xSt~+rpC{KsYHeFCR>2Ur1xjk!lyKZ$41_fVUB-aM|sF($(JT{|k0WaiAZ=Z(F~&I6y0Er&$DJPC|=WpV6np1q{OM?poI(zVPN>6d%mxNb?je*Z<}m?p8bmIw7tiB(=46{Zzf#BHwsb?)C+BdI8#2?LeMV%zVqIq|@mEzDcXuSX69u6!}P_d<6hWR*;ePs52OAvZ^?@o}OC0l6oogAisEypie|1^?@~Bxb{`##6-(PaCsnU$^_!_*zQPhE8D~{Y%3~^$^*4j^{!%KgNsMJj^8@CRjeLB(c8D)NupCL8XE;$#qFtGJ-B_vn37!^du;&{&90(@fwRa4<;^s4j-0u!-_rHL;HR}J0_#mx`ODzLT}AP>-=KfbZL2#<{rl#vy-zM6>>>UR8{@-Eh%?1sfgiP(+|F5WNI8Ea#nkcaTZx;9P!ymq_98M_F4=apZJZ`C?>u^usq50k!uR3m_O&r-_9=V_IP8|zC{JYIt^e{1Ctf-Ja_!g)&%XMcy13*9z*;a<Pj|Y_Uv=86_14qqe~25r=U2}EGGbW(x?2M*OiHSI8DE-Tg9>>aIiVI&ap@Wd#63c8$&+4xi>a>sOnad@k7<ezmXJ5>&688j3jkclmMwH4g4<MGt+ax?DmDai$XLN~OnpOqnxQ97kbWD~p2f){!zL_e1XTZJ%=ZUcauD=hq7tBmA7>($dQ$Z|D3zpKT`5hVIwC8TAZwr!VUJ{(KhXZabQnuiH86v>79??!zKTEbAR|I3o=JfilgI<dCjxjH#l!VK|Bbe~VyPL$df!kiuR5lRcfo%@`U^SmQrHic$_mt$;*oFN!&2&Ip~L;wRkgPIXhTfw*SF}mRPms9w+5de=qMcPKkPDUEP2tISfPt9SZ5K4*7eIGbxAl2V77?!98`)u38RD<uC{31#byhNY2uc1K{(xTnGW|QnNtnNNkmR92Z}WXa{pCx<#4p$eXFJlRtGS3FI~~m0hkxcA$ID=`(JI@n5+Zj%zA+I$rfQDkprjxL~hNYL!?@EgzVYssjxn0H+B$frM5zs2aUP&3G>)9JDS!db=ArP{eB1?tt9LSOfD`ES4(|ErFEj&rev^lXRvjZkA=yhU_P*4nlbgTBty}M(xd9XLxv`}gBwi`+|tsdQ<|ReM*}A%jt1(Mt3feXL4PlVtF>R8PwlJBoV6RX3=B3m4DK;QfkI7`1oOz;j_e&9c|l<EM(-Nvh=EzIcVGA2O4Brk;5mxH)f->WTa0@UqNi}*hEwc%tUK(EM5+AdV*u_Y*S;7C1rrdltBqi9;Bha23?t}2La-9yKxAE%a<m2pfdkSZa=zFqQbg^pwR{uC7X@MJLNWUGuA+eVch9Q3<lVbUoE`w;v>G;&M<okFam6Lv-vQXIuB0va36HSQGmjv{vpC!KsHTy&$WYqCJ=YqYM0IWO)*C!7=Xbo@;CCDf<b_vn%<nqx;DdYQc1#u37%`6at6j2o0J~n@H}~-<|5rkq0_?|QmfMh{+Xu5DE9B7^x7Y|014Ws>bVD#<+s=cN7`-GpBnH|ZO<!~)G5X?;(jzfq0{%0p3~ey#CD5Ag{%8$vNAN4VetD*#qqnyUh8w|+3W+KJrvytQ9k|8_W<`#5BCaLP3jOoD{quL3z@Wa1czW(2pw+uag2Dkf>Pfd!82siPO}J!qqy8gui?GQL!k$X3?qmwNbqA3T_<l!xl`wv%AkHB2R+qOaJn72d@?SH13{gZutw|B_4e(pK`qYGa4u-j{{x@g!Lv`3DCg4Tt09)k@Nt|$WGrhgL_r@(Cz_hM*U4Tm;Lj~_yLo#UwOQ3)PPf0byz*m2I0jRs``xy6}#A8q_IvgW^nj5!*m|ZjsMm*QQsy_tJV%)mvB8cdKG1&j&zr)s%WwAs``s2$^KlZWM==e!c1v<>`F2>lIoyuGC{?|K%2=&1m20=q_cch(F4cKi4PdY`!@`hUx6&v~aRdcSqZvK@QC^T;tv@-|0V0cDzd36a(vhS0ToouqQ5`0k`U9_Bkv@>{f2RMnrhr4JwpO~Bm)!$;H-fPY^TVR;tY_?FGvWI|v>CIck!S1;f>P#IbM~%g1x3}t+zWwI{q(9hu>*C<8cVzLvdxI_Rs*_QljL{wyQCqwF($PraGGcxVMNmN5uBkWp2OCW*X1p?fV(E}o`lE~n<fd6|1{qq=%myCogDYE%M+@wcF`HaNw(J9hlL7=sFx6mk6mBGxibgE{sH@M|xv}~F&ZlTNX8WjdG(6R)Ep-+5GR(AF$|kcZ-|eIP(lIa~!t@|Gh;jRfHVh`*x%~7F!Bv;fCcE}AH1*?BnZCe&hm*{(fM`JhJHK|0-ZdFg&SE;<kIu2_hNAT`QN*op23Iveyvs~erqm=R{CFM8xoN?A0h0RGmpZ0_s840c-ck#P5XayNuQOL<$evq^@zw2ET&%vh3!E;7x1u(TnVq`#_Sb_i?r>l_?b4#=@$cTzw;0$qKi)3vy{9gto2j`-c6meptKHCeZDHpfs!k7Z3u>4<kX0&vDjPIZ?`#jY->7P=gT43O8N7XgGuF`b*--A>>jKT7s9BbVR-Ic%Ta<BD9H=$tj^@j?f9C^r8x+9x;@ZXH(WBpedz9janM?TnO?BhmR(oR?84a-fe7LI(g|ZDBuw3DNsx})euMT`i%j?bi|E?DF)3bvw-Wbg>L?)276e129i|&Og^FunxlBQ4|&fKNX_I=3>k?R8T`6rEO!CMlt0e*$4hzB3vDd;Rm8u#M-^}*H+U9|uHm+Hr_2j{OAOpXn`o-9I<d)xj=CmFXe)+#RXO=-_Br_6AXPct4#mRLCt6?Hb1tJ~OqRY#K#t2&wld2h-{cm7C5i+6qvPrjR+hz$#Z#-ke3h?E1X=F?HPv4@cIm>HB(UeSno+&aYC>{Iy45d`@=F+osFhbIY&cMl*6j<DfT3{L;z71OaBmm+87_FDprgIORBe_U%*?qVCD6w06T`;sRY6GvV=TbP`foK)Yv0z?WZ@0HI$;sc8H)vmgESaR6_)7T3?``I(co;mug&Xs&3-K3_9=KTL=aQ81MS{uQwg>uPB%0kH5<cR_{QeaPAWmYaBrDjmhaS~!(H^eERS6M-)HTYy#-B<YKt9R6ZONY#Wsr%?MG)0$niWlWaw}3dq;^1C&?lW`-xQ7>CMbkqB1Z5Bh$X46`{1&mXs`Ps-$yJffR2;(Rzu7khpML-f{%6g(ux$buC2}4h6eNn@N6zUhVu0^mL2cw4TN?Iu3w#`aJ3#Jbmoo7!{XnLd4i*4Cb({65KY)B0lh#7Limc<gjKoyfVs2=`tRDq>Ug#!M81udqGn!E`0qxX0Y{jnuA$IFaU}kO&KHI_AK(#S}Nm6?Qb0)x2XrLXj|5<yXc&fb*w)Wn=!#a)>6bgg`sr|Y>-0gq(@Aq$mHSneq`+;H3W4A<BkIUy!#M!>V_9xo%Z(~+D#WbGV#!sEUrP>^Pamfiu7l4)hKkjJQEO30?LA{X!W;1Gc56QVST|ZPmd}KD!OW_^?-hH8e6kQ`LE3Gpek7PU`9^{-#<)e;(blN8RuO+m+fE%|TzSCtiC`9K%b^@~?GS5DO%cq=o4TVl(2y__A?8Z|pJzz_?4)oCiac476<SeeELH0PpyLbt!)-&T%!{8LsQ7tvx2n=q7W2o~PSxrOsxxRxYqf>jKaoT5n<i}v{=H%S@a<Vf!m6%{zotYb7?JO;|hJFN`l8qyu^rg0*e1VTPnaVxAJdGP)M_E?nSBF%J_-5o+$uVBWm`Z0oT>W}((de1Lw6{){Rwu@!aOj^)ht(~fd8nlz%Y6kQOfGn-c1VyYs!Ar@+rEP&P_zuX1OgDGga(MuLDJXGHeV!eRy}lDGF9>Z-1!)&GT_r8*N|GsK!Y7l)CLe0_TIgxd4oUfS_HIUBJzCYM#TJKT^rCC<6)tA_S1S-=7(PNFff=LY4i(?f+OQYUAmW(NX#R60<9uCX!5Z8{-gJdQe1jMJ7A1V+;t8k2blRGcr`Gz4lV=2!FB=tJjDJ{zs6$!Q00OOlIUF+9bn`JtWQnNl@_8I6@&Z5Z^Fr7`s2mL#$^47&S5%f^N%h}9I2P)!w={LriWG0k}5yzU`!KkN@VloM8%3bEkCB%+cP7_mv=a187D+O3P6S5#*}l3hN6(@QKrL~F6+TI9wpD}-&B&+S+i@eLuCg;OMiA37&m07@}ackQItb*Pb5yv|GorUat^dJy!$CP#TI7F+xH<Z4nKF~g6|*n*V>%S!AyFXr0Yzh7be>x-Y+jlR}0_+;+5<`fPbbn{o7~j+ILE>Ga5A_pLNwZK?WcuhnF<aLD3K4l$b--uAkDbdbCH|&H-BKHcmA=YrV4E#ZX7TN;0jla-Wt(ZWZ&iTq1y*AMp?SIvjCG9LZ+A^a=qzt9n35I_MPahy!_8b{rtqKY#N+3D=aY*U*wQK8z_n4En)xoJP6yH|@2A%-dg|P1ePD8ZjZK2r2`q&hTwb0E}2ZxY@3^T4!cN3ocMa?5?qWstxIsHoMwj87TrWa;9hhBv$@}64F#Bn7>-LkY1rhbXYw4x=s8lY9bCA^ldtY*2O2C9FBSvMT%xlouLR>O^+n+b2d_1G`o=H#Sz&C^JXLV6*tPbI%-_JC1pU77umCv4HJ=~>xa@zk3((B8yNNi`2NlID*arVsWNsD{A#y`83cc&*?@5@RX0gMLNw#{D!M)Od~HK4Ad$FL1LGPlf8x}lEYE3Na<!m2;TEKpWQ8QtA#pCnq4}IM0}e!5J)IZ=a*U!*i)2}je9~6$5r8W6Kcoj*m#_8J7DA}A&H+o}k=DND%&?ZP-7Y!_Cu7qKRW$MUd#JY`4rUqgeTR7FzT8<qhM99G<g6~+Ic48l;JQ~#9x~TCc6qpSUfw65Sg=(YOi`nMujyprp1&OYl{0RgAizq6asVDdrKi60!E)pb>1j(m?~<i5wE;yL6tTEmNdQ_osS*Sw{9Lxr5Vd!ihHAkld#w%t=v6ZvrdJl*4?k5&uvAjj08Q|vh5DI<h{3WZS4lPXj|q&3I~v!+Ai$OSrg(@8)$z4%yzwi-GfH)e8cu;8g|Y64+ucT;^ApSzD85GhTA3tRBMVYIzNSWpiQty>q=^bseg){?bH|Ur^33ypUwiq5f2=)s^yQzQn86V#_Hq?w3hJ)f3I=Nr+MAxKLibjK+15*uRCO{Jz>varUDFsblQ==%6x(g+o)~22mctZ2d3HD(-B4bJk=soLk+-m$)W6aFGrL+AXMVO@ULEi16RBR0H`~2N7fpd(H{O0h8m2LThqo*)2mwr+AO?UISZIhW*HGn|9!GEe+B`Uc_ZS*kZJkK!@56JC){h(kcOhNML=FWW>JQ?Ip1`0vM6K8btPj<^9l86il;ur<gR$-2N0`$+oHu-2gR5EBr&EmgBO!W84|uZmLQkP)G~YUIwy-s)%7ZL~JL<^{n{aF#_2{T9AHdx(hh_A*=wyx>mu%3f^{_*m%IN3@cLQ)hbSk^qysIcw_2dCUmZAuyT)AhyT=p`}5$rOfVJiW%hKpqPF1zT_gh1}0;&OeZh}kDI_{8{vH#3GI(eXk_c2d#&vTPBxdw;qK^G=pdZQB)r7v#T!Zd_3K{p-5+M;F;+E2`krgT<jqKtrTGI^PwcZ-e~6cps-{5ZXu4nuW&c;%Pv6%uWNaXF7{xjco*M(!NJF(K$%;dgvzG2R&8H8ZO>c>?&lw730te{c-5R<PU{5og9iiJ@j_iNUV~w(}Iny?~#C+35b28r??UKPRIM)0?xR1fyWNu6|kze`$USCsbX+Ni#qf@&6~Kl6z&`Nv25=Q5+~s)-C^cqCI4gkZlmO^r|I@SjcmNBG@0hEjB_O-c`<dS^6P}xI}OgRg}X73bg(tfnMaohaCwqQjD6jl|CWttB%o2Egu2Z*v!UP0Q;GS;Xm0VDU_p?5CQ7G%dI%N-tJzE<h8;J2iRMR`vsMg=$$YMUUap@mm$Le)PLncgWC&Ew*&qzN;)oFY<XGgL9$Z$?V1=&js>d0tLj|-7cT=&HCDd=lkQXO2Es3aK{p2BVGYq*C@q?sG8AhXWX$B?pGmY4i4|4YzilaHFNcZFo36lY}9Q>5#a&uLKus!xzMl-3Fk-$hN(pfAq1YsrWe@B%Nce63ythZ42!gv$c$wyRiZC5WOPEm{DK%TAk(!vlAcCx1!3mvTie&;4R54p{PIkQL#cYtr$9xqIg)zbN_VG{vqONZ_${sH?kWdBTO3GQv!K8LadH}`(`PO|?+hHZkn0(d@r?XlR2RdCEy<ygUhxwG^ZAX)*Nug$<*qxQs{hau*MwIl$zG4Gk!qqtvl<+&M0aRLE&jQQ<^<blKFT$;vK<FL*~N|^Lqm~3BI#+i0)7C?aAu73>%Y76I9G%(J7Frn=S+6?%U*}+nHUt`sr%UX~+j7fc{>l&--o7W@HmMn+&xhB)@<(qRSS~|XuOE(MTf1v!Ua^}?ii)5pSl`y+4-3;af(<!B?qzw$2uFM|ho5K`6lwUM<o5OsWg~CawbymO{7%bEx2&M=g{nYUnkG}lMbH|^5<%FaGFu7J`BoV_sUA#`=q;)7zsyd6`_;q>X_&BT`>8gtB6c|tQj1!gmJ7O|Zh1AT#)<00f%^KF)ltb}9)2$>HXGdL+&NrNd0HW8B831XBth(vXGD`&bS$iz>1dW{U|D;I<Rgj$}y$PjmXuoqj70j`EE%ahFx@tIHz#l+w#;%E)NW~#8G*2~qYF@N{S*_1h6(`*EYm_QZep2Y=j2ccW;h^<>uA7OGj*7~P+@V0oVOxQNjFqK*uPG@`=QGVBa#!<EEPj{h7Lx()lE0RRJe3v2rZQ!QisF*QaqNZlF-Aa{Z||4@S&9lpXPP@QYPKlCT~n0iO&)8O<~jD+f~R=nmeIK2g}?XiUF!!9Uatng07J3fSF-=*3np%M%k$KY1UNe(uDP2n#mF`c)QYMQ;_8E3E|`;7<%!NZx7B_)?2rfM+TQ+lS&$4B78za3o~Sf7Hnz9DHMn-GKp6or1{hh;BKyB##uSQK)2d0IHwBl9H+N$B<;x3=#tOiidTB6cAtQh=k5tR}uV(3b?#w!STk<05>|(Rs?45Kn6r&RA=f{5mz+jXb+I^=;qfV{h7+zNEkRcIqTQU6%nevGN^)n!2*{m1b#A>ZiHRpkOfdt>bY800n%bo6-TCZJS>4C*x*Ay2}T1njHN~#rHtE#<ZqD*Dhl_abC_{0NcII;xHG^=s@!AvPWSf+nPD<?Z^U3EFFEf-H$rmI$uK}FS=8cS=fde_C(z&>HBsPapcGK$@r=%Meow3uvgV`FgZja4@bK7TG#15h*adysk72Gt0Ff|-J8U)_mgC<KlP*=cMOky8kmiwFqD*yw6J#<6O;dH>7Z!UoRCCTm2oW=MKO17O<harM{Q@vs0Q$u2m=gTYHcUdcyvP`+;9LBS=iZH;qy1m}+x;r+W9l<?Wk;L1&r9~dS-;t=Zwra%$7VyoQ-SZvha238v$VdS6}FNmPPI^V%N-+ikQ>l1?t!=O{@hi~uQ|8j?5snqQG+mct({Vo|i)UR1(F%f&9IBXNBWf%J(^*@D@cB`jl5UtUJoK?L}J3ARYL^FQJ_)S(xl59w8z#yJXy&mAM8#2^z(-w1gEpBrY7Oqw9n7tjg;5o{5`kQmnY0y3%dbrrIZ<U5W>nH20S&au(hHB$oVAh)m&`l|0(pi5**c{Ff)=w}QEKf}0_Xn(|*bQwOR3cdoU0s9TkhqpNe*%3(pF25$*Z@o*V2nT%?=buij5kJDnP3j>Jkp{gUzja4R_o1{JFld?2{#cw#|cvZr)p*cNs>cJd8qwh>W1JY9h%4{rwAwMG01!{ks%73KF~u0Xf-hyZ(!=3qb&$Vb7=?8I3x_v*9oa{z+KjVFn+A1SR_#BbkS$i(dh8yL(k<0=FHX9#bDy%k;7^LhbMxa6LJ3Iik?fTaQYM(+azQ>-tc@;`<iXav1t+|N+^FfkfxZrsUJ*YL;9g=cYJ_=Ps~<jDF+}QqYi#lrjAGz&yt(;FX9$fS*lw9uU>%dPi44aQ!p=|LDcOF%>#}jZJ2mEhaY`l&qNKa;+c4cdmOTs=%E}4t*2l)-q2{5LC*~^(vIh2SKe5fQABNHVRK`JQ=FSD5YeO$M#~t@`!L?@Y0t2<nzOw&-M$DnylS~}TIe=TlWu3cx6*1VqFu@U?|T=jIq?6yOxQuwO4a?A=crfJl6x#t4du6}3=@-4#8;%xonIqx$#d(vetl{(miFy8h`#7z@@MVjq7xo>!*}I#s@SdeHxRfC{-_wdF$YI{`1HG(81Y>;{$w-VdQ+V=w89*Rpp)X_*v7K9m{BtMx6Wx4)y<hg;B`Pb+BNo<>wHl3@Q93{zSaMHD;*yTuSK=zvG2BfF>kV!C%kjHk3rZ0(AgxPQkz!6<~UM)`~XmDAfWm7M-Y$vrq*YS34I2n`!qKh<>l0H_{G&UTnX!Xw(L5X1^Tj@V%;DrxL2lYw6?4WwDuk|1Xu~wvs4O|g7{-POSxUkoZ{7Zxu7>_PxPLO%wRojK1ev7gz&RcjEq&CP_6Vp0@I_5UEe~j2cg^k5_KCN?NT~qCy%bD4SI+K<Y9c9qJT;cWOoV}2`cDx1dqrzr&CwyEPXklZYG*BM5|LvbwGXYwRRYWGcwEXj|(S2nNgr{615co)J*Xvg?R`iZnf$#&O*DP7)-S?b;XDm>V=c_*5bhig&ylfzvHIKdNvnVz+~Q2qdKv?P4~<U?=2|SE2_3!1q~oPuB<xesZj3~8UZEY%n<#H*AuM(1~yA^Uw9rzbA6*$+_Y~}{_0!-_!(FYD#FN453w-tC!C6`-fDH$Yl;c(p|e8l<VYEjj;P}wA<v#S!J6JlN^Km4%iJ8wR@Qyk{NysotV4tJ$@V^=K^Syo*nje{?tS<ULoYxU5P*;(kzMLw04)rH(Qa&kPMboyNM~7m^|91$MgI~Dbb$5DhrT6*a<M-pLSGrjz)4iw3muuYSEmT(U+It(b7Ckt*7nK=CZN$A?hoB~TBd#$Fzf#9yDVioxK$*xd(c+~V9aQ9{w}b3#qzD5Vn;y?cb=@y&Vf=TnjA*GiNWv?W*Vc9eq<48+>9}EYpvHchm=A#o@h(3(C4oJHixz)T)lUHcZ&ng-KMPNFSj+_jgNNj-`<h%6J%qlw`x6#YF(W)8Yo@7qI0S#qAwLxR3e5vho0}cH*P-5AUCnZuVpkZmSjzeSjWQ%x#jXpC*U6^;j+yH4Y^f%t6r8|ktdpQtVnV{d?;SVO$|DUP*?E9AOhZ0a=63h!U6z_S?nAK^338=UcYRjjCo5^wik(uk8MTEkqV-{3Rzj6Q$lOA-76l>@PFx$og1b#QgkKEX=DV0&N^ltVtjQd8cRTAOJiCic4yV2W$wV;cbq>#8&|=9yE+ryy<v8tU|YpzM{b{B^~}WLa}4dq)_$fWKgF?@Ks96EsVk&ctUPuodkk`O2sH~93X(hM&S2(4(1C<$&#fpHb=N|}i6#@4S3u+s7wwW=iND(7ToK4YU;b-h@4w$uG?5UNgx(2T@aaGCzXl4=)nA7NqS|a$Rnx_VKLAlktebQ~2`S*!ryn46Is6UkY(-Z{-+kwtfyxU$$Olq`&mHl?nC2ZxeuCqaf;Obat~7Cot+x}T;5alrY+49eB<@iKufRboy0_8viSqk|iNljEb4qzyngHD;K9+xI_L^wmJLS_PQPgqwa5fYNP%D8<+TnmHgr|Yiz+$+qIU5BfswbGcVo-?QyZ&3Tw~ht?TBFr)PK`X-^esV!oi;scK)5wDzu^laU(eQ8g%9;|8FG|9hkYZ~7j8wItyy=_ET=6;TE-Rtu#tm|a%oiVFwDAf&U!7PM&qO9?qJ?5@Y=~JNixp14x<8c4+h^}v*$;9Y;2}l1LGTEJFE3pnOakFJ#yJe^?-f=%j5n^jBiq%Wsgg#$0x6#0~L@WxXSD7{q#Di*Z2b&HJq6SQ?7;GNo5ldj>pl$QtuZhFpxyHv+}Hx_*&R0>1fGE0KfCZ<RRlI;RH-gXSEswDb|X~i)T)#Eq8eQrPaS*YbM!Zx3i3_NhNvd$?jV3q#|?U^iy%4)i53ltLezBxv8nC$+;x;f)g>80(<(n?Wp#;m{tV$_xHefdPsu+EBXD43l7MvWah4K_0NN_j)m{<Tt<T{g6BtgY`tSW`j<m%atKO{K4^-{YgUHFBBxoGHsXkIx!1}d@BHAw=)7Kj>6!M*+A3LI;3SxU=*-Xi$eH-00;Tgh0V$}~w0c%UBP=zYfP#u!qAGjna8Z6QU4dQ9nMbJS8fvpQ*zJxzH&~QbVxaWLlasdIQ|~oNs{rw>{&cy1x>%ales}YDd!{iu8q7T7MyU<XU)Maa%WP6-?Hojy$%mbX<@}KX*rN%O+E@l(-d?3Sj*zgV)o%vwjUx0P%~PNl-^{w8BI-3ltps!u8jf6~Lo_Tdd%eg!H#l@`aKvse-MqhZg%kl>1+8p(0R4(}sf4~Qt3}rwJWh7k<9~#tznmxLoAq-gTYupmz;$Mn7#+!y;5*MCpUwG##X_>5DnQdI{#ECap8{?lJ+pPWIfGh+W@B#3aXii#KedZ_q-{?6DaFPymC`qi(+wG0Bx5^=Nd(Mh0uwod9SV>exZhS8fO3<K+!EHp0wM%LGr}O`MdWaz1)cns*8r6gO8SEt22oGz25>^*fdhn%L_aGUJZ$_XSE4j2<j<1PG;&cCBy=X*>desG52)+vm0vQ_ip~KH{1<NyDuW<Lp<DmFumC=q&Uk4J<~Ko{;mVpk&PB4}&1J>;gQfJ5M~=`BKRF_1(+q+AebktBw@}RO?ZXY=h1Y)_x(1-e+O)!!kI+Map4)PxJPE?28q#1PJOrXvEq_ltMrOwK<28;KqT7@53Obw0y6d95*cR)eh38g8sm$kt{RTD0l0y`V`P~ipK(42Q{9;OM_nz{NQNu<Zn4jR!uuDDS%Q7eZSa9bm0v9#j39~A4F!PU>1+l0kWX>nPT5;6CWaDAi)^~MAh32?|v_X!~AZ1iU)ht4Vj5in&1ygiB!^o7O)92MuA^|Znhvhs43YKD|%Ml(%Tui=l*XL$D%_`pT&<;|?>?G<>Tr|w}xw6&86a1QDOUubCN1uH5coMqD_XNKIK^biIS)ZHP_x71xpBq<m1_CB^6G^sSEZxaqCKO?Wf}2`LjX>!HDeq1LPQ?RU{32@)CGAP{=+sQe=j3qj`ZhuuT1R-1TJIcx+u1<aH*1t9?4MF%eJJ0%Y8WVCXTW`9GOnRjdj<_aw|5JVXl!`+>ENXAxJyZF5I=C#bO6qLNwsna+-AS}8Zx_JX6;G!`_o5Vl#EjmLxIbk`x){`cL{9rve~_<=W?ba5zqe__kz58e1Eh@4^L#%kR(vtC1TQ9t+edeZ)8_!_9Lfh=%z=;SBg5oVVhBfysk?HhKVo)fH%stG*wm8hC#RWd2l6|PG`ZH5jU1&Hjvi8?XA6!(T1SIK=81b6hHAKo|F|hf%e7j*PnwI!wd<g|JpWT7%i|c{H)bk=LYG$TLVErP4Sb$9Dx}BCu1L;$nbys)|sG_ky8}QWyPuj;_r#|t|WBKl<00fwW@iQ91D@|+_R1L(&|aS7xC)Ol%bJ=M{qbk0%mt(BZ!L;fN(Li6Pj`MO@VF>g}9YaXDA{=qeIfItr0$yYh^5<Y|1dz<gD`j+rQIfm@Kv2m|{8s7Q9A)l4O<7w}syRvq?28_k91WuTfawHo?yVJ;1aMGiWljI11>j6pw@B-;bNx6N;g;wTPd;e5nJspK5@Ef?~s-Q&VStLE;draun9ET?ft!0oz)gZqG&H7KLAJH-Sx81<5MHC3Ct9H2~87m2Pus2^7gM9i3BbQ+*!$iOGdTV%A@W@1gq78)sfr1iaT+$o){vP{KSVIm*E<^2d{(HwZSjIRqkCyBM37o#@Dfx0td9Nc`?wO%MZ1UPvECS?;(nZR*@}{b0>lb_yNc%P;+`3qp&!JMni^M#Ga6C+jPXBE20)wCaTyF|pz7qU3(CntB>1{!@zhPw`t#!KNI_hH*(@5*Au2Hc^7kS)=&|uMH#uFuU#s_sX!d$cJ|{MImu7$ti6<i9?4NM*9ewdZFDq!;w8P5*oFQ;+x*u@^Za<#%9dbxs|}(gb~n8em>52Qvp{^dgmnX^WgX0*7M-^{W8LT0n>2hj)-f;cXc$AiJs>O7bx(a$;AopgAq-Ouurj!h5nnnkbIHuamBuK)<UBm+PR}dF1}MJjjM?7F$t~+4&O~Scx6k?Kjx8fp!P8;mXhlY0nj%|I_wQ(7LxCpc4M8!p2dfpnVJ!237WJSZ_S)sn2V0{f($XUUz_VJoN>7^{M9+&vLqE4%5Uic_PDc}HR?rToA(r{Q|_Kcs4302Wd4rUfP%u+rc|1Um3aoihF<KbTjdOZ6RIXb`}KT>UPO;9kO0F05_7Y+eYr?#b&it;--Giv70aXEm{`32S6lQeq+h&#Nz)v`F$Rj?lBezy+-vB4qt&Wfed<jpI??R>ad7^s`wEAI?l|sdG!tbttKtpmR;?mcvY^nL)av{A<+^>MM^Tyx6`GD`7i=H9ZJ~fIz7i(wf=3>Qzamn1CF1ZW`n4n`S9i_5U<75Dfw!*WD{KKg;vttcq;BzYpcM8lT<BjrOYdxXOB1M@c3P+pPPV02IxF7Z!^pn*=1N^1GUtGrcQw{fJF-(yFPjd&9F{4$qL!Hal`vf{U2lYoDN>`^7m?dXw;NuR5}Fbb5Y4(dsqP9#S*QR(fbyoQ|Be;!@4SIY+94%6h_t^b4z7F#x%4RN^t*3=StPfiloKfru3h4Fbl^tczZ1n3h2Ds5A_Qivscr|Br>)bdRwO&C?~NZC_Na6)Gem9W@52AYWm%%0KC0)08cmUd!0ft=Dsyg*cevuwd*11Cy(g)F_AU~Ml7D|sy8xU&=Ome9f4y{;s)o*EJQBr*$h4`>i-^nCV-xQC{iZ*SB|nv)86ng>-*F3wE{t}&(%;DUwt^D=Y7EI9hbs%@(7HESsy__94J8Pms<YmGFjA1vklZNy^w!igpv~F$0k`)p+!wj6VJlJ$bFP^oBgm@=gEBh@FzWDWt5aVP#^vBxknXS34sa9Av9s$|gzPf8@&yPO|ACs-PMh_pO5#Y;1Bown1pX^-bB-nDN99g?CMXa|c#ta>saB$W&dYmXl#e)_I5mE{t@V@5R>NLWd=ZV$6OdU18!srjT7SK9R3OM>yLcMP=xemjgupk3(eoMlM;|=?O%3_QI_%&g1`F%Qao@Zp8$0Zu8!*|lM;Nb`szlWMVyBwj)wOy{6tu%9%drPeFD%FH1K8{V-^_+ePzR*XSd`K8^zkz9H+;;=<I=<=Lh>bKe(YqS0)K?sv8SJTv3BB>Up#v}^*`?3gX$won|v=*FJ^2)d1ii!$PryiGt5s1;diD$|L*m{7Z<~hn>J<cJN1Pbo%T-iSC_ZoZoPWXf!<MqGJN9t4Fn74e7ie{-og3yu0^uhn!|3Fr!rrK>`4Km<>^3i4x^-={VZLvIl{MhwAVblxTCW(t`57sUjhzv7ll4Lo?g`Ce_d<Nzg~8I+oPzAN+Q=J1SlU2s0S1woy7*cZIC#7Y=bkgwc&!{TyLetLyM0+HVdCSxX_sIbTPthW=+x2ZmX%v>6~m+E2j&GS5D7vCeDYBt#x~yE@)F;>?jsUm3vxIV0xN{gOe<}*#TZ|L`XUN@txE|%KlscYZ-E^QL>qb=V|_(jb$9R?AR&qvdg;@^+lvNgSy=PN6!9muBX`BC>3VU0GXf8trq4q#KkXH=3V=~Oh{#qfpFW61Wuz!?%nrMQ@TrW<J5Mx2M~{CaN!4pv%!r^iM$sfV+ETftpdf4ic|O5@*&D`RQ;vzY?G~#(hXm{i8vn^l1vTp$JIry$P{)KA(31v2w{(aoK)nCUh%?!RYKTF8*%QYm~N8jLbxI*>(=!V#lJBNh`eFO+>2<8y(rQuImTlpJyovQi~V5;wGp!t$?*7SeY!p|5y|ivn<LNjkDboZE-%=g$j0@uD~41$t`bDmE{732*6ry25lYF(JrMmue#Xkh(!yb#v9e?{RyHQ;(^K`?5!0t><uv54oPhk5x$~(RSK1pP!#a|i2{%&6(RhI{4?rJeLMBCR*#W2>;VEl)fPAwygU96!A=?k7(HQoD&dRhxfb%-9!4D^cse?8ch#cMsZKvqHL$91^+1DK*h@AHs$N(x-<6zGRw~xzPgD>6~rT2CdU5YfJ{dYf5uLPzc4@1tJGr$D>tYnNezA&Kn(X_l~k<I;8kV#qTwusN3kgKp<nZ6ls%Jr@@l)~gOg!+|I)q5~i6>SwD3cG)I3$eZklH6WW{`NL$2RYfR7DbJ$72PipDIX8PP%%&|yj|zsBne7H#K2G%AO4}PPA5nC_DZ7~h$Y#35CJ}#BNF${epBRrf9Zcnft)pWBTs=&mdoW3=F|Lk-6#>c)WfCEjj%D%+_-@D5OGG-)-*kl+VK^~9L87c2>|dz6GhLatw=Dvaf+3Fi6cv#p7$`#3AheX9!}4PI*=e2uso~}mJIkG>)keHCWz$%&Yy@;8G%Pkqw%jBwu!zt3m^>!)gshA0~*N&&DN&Vp@nW|#ZT<3(Nk`3^*_J0|E#`s5FNdi-n*dg2oRaoNdPAs3i=(I>K8D6DMcQ)0u4W47GM~aw@(zk6Vy+GLr8iV=!R6uh;K3|peRp3bCn_(y+i@l`D4|I+%x$Cpvph(t4gt*5>A$`8+69`gYiM=W?R`$lf{2Z5vxuOg7B-+bR-b0fl<N8OEnKkS}tS6y}W{*$%1*2IiDKRu?9mIGfzbqJN!gu>ZhFB2Auu10XNjQ(hU-vam>xk_He!o<Lf@OU0;x9kR*AxqSuw2c7j)p+;sR{$1a)llCuH`ro55-GTHp~hJkX~N7hLPq#feODhoEe6zj-nTKo(qPQ#!H^Bs287QOlPM)Hef)37bgUJa(Od#bU3?~A6k3;brz8{$uvA!4rre=WG6Rv9P6EKfMWu+aVL0W3U9!Z<KmTbcuh=c2df0O4A25i}Ko*`2N1#+dEdf-`n~W|LK-MuB!&8#AocvflJS+5i*Tgnd;P#Os^FKA2?U83U52Pb7o4-q?HVO5)2~PF@h)au_9PvV+9ILJtx0z~j>-E*6hW<L^J2G*|?s(qV$ef1-StpG-}JbLloakv(?E!VSA`!j2s*Wu?*~hns`5qYich5GHZ2V73woY=T=y5it`$XlqsAc_l&N5B3}WM!U5#Q8m#Y^xQ#P%WqrIFMy;R`UU?^flNSr#^~&aH_Qs!9CDCwf!R@QK#IHrW{1LqQuTn|s8vl@2uhRM3qHfSiH7eIste2Zq|s9pA>j{4dq4T?3&(z5JNCk}FT8w0C-_!f$&w#8rW<pMr63BNQcaX`9Ae^99)*}d4x6Ere*6NTKzaC`h#6`zun;BP6pAmZhCg!}+~HIu>=`6g<P8Gu1xZyMx>Nf;)2Hw}`x}fV3lsa=aTxT<Oy9j&0uDLVM~P8=KQxK?yT#c68K?J<$;8BckA3jdOW|*e_+x5wNP*4T;&-^4X~blN8~s$h+f)KSL^y1y6Ke;I&8a7NciE#1gV{`<D9x_I4(zGF%F_oXfBJfM2>y<8YTnLWb+&Hu<N3*jsm5cdB%`jdj_k*cg~h4GBT0neYPJ_U<zT^T@Yq?jNWHKxJ<*p&WASif8v6o`>7FdkssA00_QXR_z~+jJV{|dh6gHq4jcvL4TATBWe7#fDP}+okZA#*fQAJU~OpoU3ieFHV#!R<>2N1>C+BW*L=p=dhf)P%xUO?X)(HSi^qd{-n$tPl3(U~$p*tv3#y`{#yS@TnU0Ioin?5;XVN;JHimXeAZO+mYxpwE{2=lqp)JhlRgwJU>}QSpsLHEXQ~B7ePpU^?C0z!N*Bu8gtjW|)IuwF$Won~)y~+-4F#z#q^aYt3Fy9bDW~41gx00y5Qu6j-?G$lZY(--2Mm*O5}1TzPbL@B+|GV7`K#5Bg`Xx~4C2Qe@?;+fGe*<%s!dK(ZwK2hpg?bT!P#a!9{C6nPotAOx}WcoP@)JY>;5T@r=fTZK}tqr7mU@`?@BcKJ=Z=!LNYO2B>wmB*DNVfNRH-OsP<Y41cR;fQX>bZl-MfCXH9So7sd9Z!#Ntg*5qs^c`66@Yy>01j%g%Qg>_lw*Bm7!>iXm{KuHdj~|`YTyMmbR|uU7O5>I3o*Q@Ku_xFBZg~XU506xA{AJl#a5^8b5cMDN<PNId^XoPZDG%i{lZ#k98VB5eyFm7)rv*ou$R>ck$beul~GE1ayZn{`79z|b$0_4Etiw;uY8z<xX{$ZeoW2#He1iejO96#8=A-ceT<ET{g(15sa_R1-?^f3w>5N&2aW`PIxPkSG|7-RMAABOOh)9>llN407TPu`^+ZFEPZH-ci@!G6_rwQn7hgX(Jrl3_I@k1h(?b$ANO7i{@@`s$sZavekIGAt8J6g;>dIr2y;jMdW%!%I-ltoR<pyD{-~SR^{bQ3aX^?^Ib<B1Wq&bsgUCJ;`cCMY0jQ=M3@bBbUk*k9-m(-Y{p_zcU2RoMDugLya60~2Ja<JD)rcw+$paZG7)afbFjvIfcek!XOkLoz_$fzY|AsiAF#tZ7ttFqK=xl99_aUQ`C{Uv{(l#EeX+MS|(rCp4Vfb`C0TGW(K8b%m()f<y|C`Ls$Yk-F=0gyuqD@{B$d@RSx8$(Bqy0A+}cW6+9qadjC-h~T;tM}mS=+LO*vDI$tzzLHW@6DTV?jnG0ryC2S!`i3Auy(|uwW+Wm=GKjTP_MICbPQ1xa<n5_`rWr2%1)|rh=KXy?BJ6fMRXwnP+FbA#&h6fqb_!|p7^(Qw3|avJ~}Ec<g5s0$I_IXgN78uw)-W9hF--AJ98Ke%njwv8FgY(rXe~6hj7>1HNX_C5zE)?wA0AkFSau!x9G|LXb0rR{;hAENN|j?Hf>~DJke2nIxRS6azG2^Hy=A@_Q`*qW~_qyU)@A!Q2d78g15f0qM|$xtn>ZmgTZYB^vxE}PtQWA*0rrnMw@ffg}sl?sRIP!Wtb1y{bR<v_q(%pyld@n#N>~N<4{uX`!`%S0yAYw_(tBq@lzc6{q28+6R1s)7q|=Lu&Rm3{Ohs@+h*!*9*~h!cmLZv{R?Mt$}fG!^Bws7k|!%noJU6Iga_+l8<JDG;$m|pvTwb67>`;_27UG4+q(bttr?p))NjPE>2BcpH8<kQk2%Bl_&9bLkLbfF!>%MwgNcmsFhuFo9#De@o$vuiv2Z@f#365%WVMkPaT<YG5o`yQ5v4_9c%|PD7G#=gVR!vm2s;uk3_X^8Cx^Uxt0kh2Jb+QazcE36vYH?4=bP{Gio1IqBEyUayFsA9mMI|6b&JsPUB&y~Tu@hFIv)M1775sv7~6!Vd?2r{`Z3j%nzqpY;@aSw8+@dp7|wo9^R}7DNz&29m`g?7>o@yb7bU6aH5UM>BighFxo<NlBtD)`-3Py5^#P`9!`LrBz|p=&6}Z|I07i(BTw(sqppNsk0OmhHps_nWhMdpX9bu{ASFr~ZA4LFxxy_pa^DYe3KQa+5<3>MEx#{^F1tqA%UxGvbB-qBBtOuqg05Go46=j_)QTGF9+;Kf*>TNf4yd~yMy@Y46S(?u9fBJPKyt%Qs2q=3#)uii(coDoJF^L7p%!Gr5sZb=|m36hTG5X?C(;0)HEHt_O#@>g2Kv$iQ-X?CBh4XE?B+shj_s$-=@!;L+`bJT=BLT4XMZ~@OP<{H*$%$Fdv-r@$yz3!6o8WZW9Ysz0SE1s}@*rjOyJ4vNG>w!X7A)eBtmoF?%5`)3xQ)Er>8w7}dy2w96peG$Vy0X!hRez3(#aM$L)UPpgtY{SjE`W7(GW96NP;#%mnvpRH0g#pBe1%Q><I=~1m=x_l%UU0W*8JNxhH`-P?jkN)B(l>vIT}T@N?Z!d=bHO(64@Twm`_xprqLQcw2&JXviZ~nw6SqHJ!o!=cc^K+K)UknYDj1>73n`6WU97_u=FT0xw|V{3wEefT-?aA_h1nJUaocVJ0L8q!tr^^O!*>h7s4yt|2A_%NSn=>FgBGv!Xwqo3Udema(H$nwZEY59Q_Ta4rYb$@zC33AGV+5XI)bE7xZ@=uL6n-&`KNeF2Pmj3MzS#iVS%tqNS;Qj*Xk{k!KB8G1x9DC$^3vH#~^KKXNdM$$%|Fs03@b=e2J|Ai7?b_Va>Kz?WY79?B)e&?EE<nJhw25hMtCT9hAhZ%5Pv&03YLu4(kwt3s^>6fWc1{ma2#SaE5fw8f%z3r{RwOhu8{pzlS%yg`RAMQ$tjq_OvcpXY&sQB(Q*Y6gWFu>ZzP3G{!GQF(d5Eh3a*IUhnIQ}dNt<=x!266A^y}|XfBGqC9gm&5Oh(RLH=F7{FYjmyND&qIkS#Wg$-w4DgM15=5C~qAtGJ=Z+XvSV5?OvW&8ma~(ZV-(#VCR&g9)C)^@B}GocnUE^wAOq+QJUdu2g(J=z{<5YiyNz(X<~CP>KcLOovVvg0LQGx83-$N6PoL#*$sdoyd@z0cLeGmJvm4o^1$l&i-irl8l`NWS7Vc)$@O-is;{++);P;}v6R>zjx3eo5|oqC&1DZj?!cb#{sI&JHLLVXlZ<CY@v5Gs&}JZT^jVl+xM=rXR>3{So+|c4;{}II<8ouU6N^mYo&Lo;%snBX%K4jvb7}y8{Gk7*o5jILm+%5q|Irh29{??5R=9tA2UD0iCVy<<&F#VV4Xf<<KX|^m&w$c({?>z?Y&gUbp<A5lpf5eePp<-WcX1wkrGk)8SPcgb*qQ+}NtjR3+Jox$`OY#3S>u$Ep4IaFP{*TLg&{^Uhlk*~wbp9$*=D=pB)+h#2|OlE5%Ajnc0dRA$Qr-5<*l)!zaDzE$qOx0BMqjo^ZEnjzHsNHe2o5;5cvs2pI^FYM?ks4-7<b+B7qI<%$1J{i%`?R2CV=VpL-LB{@2r?ka!YOQ$$3^WA1)0`4)X8@M7BD+T0m3rbZ4nt4aO*iB`FY&O;ldUYsdx6iKO@adO^tb5k5yz%_E+M^zt#bqmfj)EatCiW|<l?ogSYpOnLkNf0+|aB0QQqGD)Qo9#7eyn=h#n$)7V^DNAF8UFIh*gGTW0XV7x*@jv(Y9=b=b&5=95gyta-gIHc4XKz8l5RlQ)mq!16je&&U&J>`be>dUNizez{Z&jZUEG)cKixlp#Xf+=-sN`mept$2hP|9tIcckKO6q5N<qdY)&uUN)8`zxX6xKR3%nBB%Q3`A<5{<_Iwg=iwe^f5%z{ttR(b<w4Odl^#!yEqfN0cF&jO6@GEqG>sJm6N2jR7}9=#xOpag}_+a_uqNQkZ9w5lazucr&bEaVdkLkFRuqemY~30}zd1a`rH+nfOx5++JT?ZFG}t8uPJt)K)7elsh`{w<YBKUQv?`)gE6t&^}n=MN`X`VZ0FbH?^Ulq{!CsYQgZ7Y`zY9#34zLF>Q6>{+D+KcdxLm2lzyXWMYo2T{7H4VY*O?8`#ZFo!0z!H&Pu~<^+(TIf*StXLWtd^`qNVR}^GH$ACng`A0FGh`L60uEHaXw4z?kIH}>$wsfb^2k%hRFb+h=yxqTj0kq|5Wa0Hn&?gd_eVi;m=a3HBzkCkbl4~|9JyoOKTkAHQj0v2XnEc;QJbnE5EBy1*$B#aB{N)p&do=FJOcC_%s<Q=hd<oFefpR!4@R6L<ek<M1`him3@q;MN9(XOnPL5m!+MfU<Is1B2zt#*zxvV<N-o9=-#vSKz9LRw-H>Q4mJg4LV`FuKh;pjgc_*t~{BYWk{3jLJQz+@1ockrOZOn&kx{l`Js7t4~-ZmOpKwdAMU5XNUevxKRmFC@g{AkSNYb)>$$xq+YF{O1jx(1RsDiOG;%g9u>$E%%W<utmkE_7zQi>m9{HT^iijO2;uw_`M4d)p=*9fO?`|1|CQnNLSs>PT-qwX8zB<&EZmV4wgw8Z;qY3?)QFo*0*g3rtjz_61&g$m8XtGAE%4eSxN}8P@V`~rylAo!#Q5cJH)eUPn1WT;91-=<(xyw2p;=6mcx%^lqKcmgj*1JkZeUKQpMYJDbr!FD^3_J?r=T>YC?iDtY`Q@xfI(r{MJ{F8D9i8#t?2UZWFy}0tHP$c(t=d7oFh^Z$kfE1e=e;W!@=(2jC|=77Y}<p&&Ipi0>cXgIfK!-{)|CwQc*K|20=BG>q_QFAyd?!fR_W5oe*W!7~F1`k)`Gu1hKQM*@5|kN>^=yz3F7V=Es_6|$d`op;4MH@vvuXJI0G<!+<CU?-;M)bzjz>uogw<qhCX;XwE@f)x%}1hD+Q^iQSrEK_@m$Aqu`4T%njlf@jmlZ~J`Sq`=NTM`u-KC&GkqC#3JoQV;)z918Eri+_nF^gI~h|`PYh#3YHl2p-j6p!FJOlj~vXAC+slJ8kHil2xzj&Vwn^F33DeDPsiu)wGd?8KjLsuGHeNL9;<4awq+&F03+reR=cD~oweeS2S&>{!1?lyPV?%{ZP`j;G|T?||h%d9m+SazHz6awHS_ax!)hP7OU$y>^^99Sf7yTW6S(quE{nH*I#<L~Ehrfr=0P&JO#qtC13Ae1&2Txi!^{x?QkN#KpD9MsG#WZex6Lt<_qt11NA(IePGy^@G2vs+EPq&gT~k!*!mUJ217TljGxP#-s$+CP4~?CvkhRWP(WQ$`zQ{Kv$hw6&uev8f&f6oJ19?FpIYW;l-dxliC^z59wL2dt7FY8gU6aCo2^$_*zdul$>@#=DBUT0AJFArRei|7yO9Y<qGP~iFjuiO~W0qa5i}g_i?e-2v(aVkjE42S5y%{L=dbp_S-pH2z)$5<G_@I0v}M-z@ZU@6Nb5gov);u`pVw<;Qs%5$LQNNY|Z|Y1@j1ad_)h>*B$6@@tB$x(4(u~i*2CiW1p0V85VNT!o?ky@>%GO9c^ITx=O`trsv2uAErshy>IvWa=5`a?MOhozhF}wW{8|<?674(x0~;*sO?WlED?zxf8;PK*hnz?8e-{tH0}X%DB^c>aveIBGw>(VNz^{MdH<_>Gy8SQQkRw!V8E6Gi<;zEc>a@|wV?A6S1tW`2<T(PHOuu1ffj_h!Y+tF+z|%^%tJQyfyvmdO(&E^jc4?=c5=W52iw*wGe@eax-?&Fe}DG#L~E7p`}Bz;239hiC4*Ejes?68)5F>gg5(=+dH@Ozn{71~SH+$&KEV7t6p(3z>fQO1YUs^&1HcN<LIsZy&%0HhZ;<aK@di2^;r3a@-6Zt6TsP~YwVSgecnSme>d@EJ;~p%4Vi#==Xj!o3W0+vFRDJkmSnq+#YUrGRW<YVr%SxVaJOM@69uXiEBz=XR><j$?0&5NUx2=MYP9S8WD$2K=N&o8h7`F>V=(aiL#a}oy77t4^UQwMzQAyD|bUkb?ET~<n*lx}lgZCDioOx#43agYt*AiNiji3nQ&AZ4zUGNMWy8Ez1HaX;YhDQ?#u1x?$c-;m<sAO=5Ce2TrwIngQilBu6jnVMpMA3nd^_#DH90+zlHw`Q%^>pite6V}(-US;iy&*mS)WK2)d1CQc_-$ja<mb_G@+bhwHCNAo|D=!2!p0gk@X=NoRb;ietmqD+veH$C7zaw&(5{0?*eydN$r_>v<agipZ{9&g>Dj{G8@v6_{}LS!IyqVoW3{opsMzL$$Z7%?6e};pq-qt?*8A#WQ9P6eqUe8f4t;g7in<2BxiYx+hwr|<fBVkh+LpTR?)7hhp7YBzGAQ`AYoLXzyoQOPEM4Rv=UL}%lthxpZqX3D{23(I-pEurpKxA=nMme-XtMdyY34^Jm=|#dvDCnaCMQy#36xpqnZXmDoAW0-Jz(=gVl<2v;hpQ$n74#BEtf5=4cye|bJ6%^I0xt#W|$@9t>8|hAn`m~Yn-(4VCjPpY1~84;~EhmI`v)xb3Cc+Ax*q(nz_4hH4gYLzXV&{6|F|KpqXJAXy`NbB!x<)r7HsjE02!@wR6;Y#mv0aU0UX>|GOK7iU^Pl^D~kq7poAC&MxzE{p&Z-lh1XLF6_Pa7vNnh)~6h^4i4Vm$<>wSC>PWL0H8kO1J5!=qPs$FQ?bAbAwb~HFt{M0a4p1XA2mkn@SrC#p-^)fxHq%_L&ax@seeTy>hw1j%8<<)`r2J<#dH8t>Nnq|PvYkz`MG106HVBy|46;Qtha&v+}!&RVIHUzFA{tEM*k0Y27mf%WKVFE>c^J{SMTHl5)2oOAw<F#iA{DM6M3P1AAx`w(KipS#Q=#Ke>U@34uaUH<somkMwfu+B?{ud|2;?aj@XWe-Fu)aX_$TIZo6ThiEOoD0}QrW{#u(*7;n~>JPL`?GCpNo^1QMzbOkRS><%SN3Eb)bR&;6TN^=y=lE5NWztQB<&y4j4KhiWO)&Ku(4eWhqy=UUBMsE_HoBeMR8*TJA*(Mms^zhrn)ynN#m8r+hK~#&$##mMuBVlT(GNxyEteO%$o_I^sZr<Va6JjM)h2QX<9gZ2|{#BksjhA)-$n@pxjR#+To&sT7j)qH_^%ntTIG^?2>tz&F9li<}TJ#F{ECPAz^^nnm7KSrg;N{P_BzxB`Xl8_B-}2)y3KQ<9RNo&`A8zC9(AR{Pn`JwWyITyqyn*A|l>C#^Wi^!Tv%WVTdniz8>qyBSb-T#Wlbnuju0q;``7xOXG<Xq-`<g+xybamU$gKgjpfInX`@Fj~`1B3a3mTQ($AzMPVzjQ8x4<D#{RX@2_ICeY6gT_c$Cxx#2hXPY+uvE4p$7n2p$vDa`WH2ZdQ;+#Gdpv%9Vc>5ymfVti?_T{nrZkqdC(;PMl3vpE5O$_cqqnV0`q>|*}4Z*b8@c~1|Q#1eLFk2b`g~ZTi3uJ1#K`eA8dR%D@?l=Jwvf$&4oIZnZtw*4!>AEuP=__I6%+Boi=nqV*&c{1^&U7=~^`77-k#u_)3YO4$tYws0W4t0gr($BOxjaW?**xWT%X}QFMHU>4pi$`NXH`!P2G@nT=AM9zIdB^Q6_E+V9lhiz4`G>iG=EFnq;;vx@2xU-9~OG5kuJiCahWE~(4BREGipFNM&WrQEL#2lJfB>^`Dt3EQ5`>2O$bD$alrh#q1K%K+-)k;&}vbav!$c4Q*e&H_%5xx_oi2697>p&Ru%R9cj>-~hw2({@TX9ZV__hc1CD%M*e*%9DaTKSN{joz=<-H;?H&z&vf3*p5hK$IQHs2R|7=;GvOuNE<T4XgAUnITeNI=r%NESlFmT4!{k^dgB;Ge`rRt3x-(hzy@$lFgm9ix-vl7?5E(ULjkCG_?<l*cQV2m{&jf+?CNS_E2~w<vBB<BGQ5C|zT>)QnayVQ0CGG%m*P3*;!xJlfybF08hwPT((LwD%gfq&XYwk9={lN=R2aD#{7DfwO!+VloTBr%#E)T&E_zRIzT0WFUg;E<$1#YoNHzHv-DH|kP4T!?4IF=L2yHIQJyY0_l*nbdbNOu<i%Ulrqu?>F6|`s@#+sRG@5sUL@9lm3$H7}#DNlY?UdkfN`9}ES@Qw?2#Y|+Q^gQU8I7pIxA5oDYucL)6raUnD5T;ljA0H2|UO)8oA!EaXW=BPl?k8pqeE~Spj^`I4gT~RP)TA<L0u*j5sU9em%kzG|8Z+$0PQYE13Ar4pU~@rH+irb52zWQnHsB+cSZ8ZuAtIgY%+If_Gy%#=$FldJr?d4_^=1pmd#sXqX=@dMlx01H`!;=s47t5>g@VD=nKS-(lu7|IDO)u6v4#4XvFaxOLWVW<I|m!6>y7+&)L~Nt$K0a?4KcQvII;W)NfGHX>Bz&#eVj9~07Uz+>)NMM!^d;by6OTJs%U(DMy2PFbp4V^1mM%VW;pP6tW(xK`1gl+z^VGF>}m4-C)W`-f>`Zn(6OU}g@=lekY;|c^H+cr>u+N<kjB2g$QVe4?=RiJ7%E1Hy`lvUM!VN&nW3H*dv^f#07{EwUSuJY8BT|3MV2*S&oZj4@yT4ex%cT7bkA+cY|fxH`^Ih<5WQmi1&AM#UT>?2{oO>1P0w2bp|_A?i*~7+gF6jq2BIuO8=F4B^<oY+S**`DTg}xoNeDQx)>C_bvBKDNRX)uV;r&`k6i1X){Y}2HXc8mLNF2lsXj-TC0W<0+e?*uSafR)i?Z5kn!Up6;n#lAw4nj@L`wMGVgeK3c4fFLC$Y{NxOKqlOvX^*Fpz1^R(R>K>SXZ=6Gv>0T3k{~;r*Xbd=ghZEM0MIgrkBe^)9{p@*7)Y-GMvefsv~MK4y6FV9ufx|J%16IJDM%VZXa+SP!t`(lr4@qcn=5wTe;^jD^p?P6#F~Bo}D7b5SnoEz39ka?KcUHa3M}ABl#kOmBu#tW}B?>kjqaC>1w=`HVS?KM;Dv`kVw@JYQG!K024`!#>qXzkoTM+)`P&*8DFnoynp+wtK-=gO0}>B-}_Cwx|JqZP79Q>Mt!lgc$g9!gSmaCbZF&t5`pFu&Aa$<UC*HmOSd5V9j7-admxyAM7Iq%DA(UmKi|LoS4BJFAwkn=wQ1C+%se0BSoYnw6bSU)xBXjp02SOgnyJ3}qjLKhEucNi<SPrhh>(>)KGaXRN)qV{qpKL=E4LAbOF@7XjWc$7MbXt-w*mj;)>H#VoQ<pZ?(c572_H2NN%|Q|YLZG{zYx#Sor_`MqU8KbFzJ*oMJ`Run=DdCew>a=9`2oe8$rHPH@KoWYT5tCZ~A}OhMn~3#lh7(@B@Z|LGn1Xx|+Quo0ECdN{>#AEH#;xrbm~W${vdpI*FYxrVeV^v-RHU3HFU}0r>K2QPG#tJqFP<OW8{_C;tG>*W7B@NIoJTmi(u+WxZ9RRikUFNJ+c1-fF1TiVzLkf)8cc={9Nzq#Z%B)Gr-K%%?Huda*QhC{iXM1RCY_n?Ls7y8x<n;2A&Lx&P%ZMbZa{7TrM9?FH`iCIyiNn@l1feL>yciZ;D2Q;C=oN)kKS>E_S#Jeqof3Dfl@#F}%8W56w6|7GyuuG;_GZ_vNzw$&x9{(bY--X|Bn`&N+%^*b=Cd+*-ij6uNs|KXl~hTuEbV3zn5h~by7-2b2V`nS(%WUIS`#^#1J6MrP3nt)U5m8r-0b1aL3(I)v~BGw2kPIs?!&j?9NM2;$=|KTM)60&!&&#+U4bn{e*$4O=!5`qYnSG#C@_)h-|Xnd626aBrd6Zc{Qf*){loBSo>-eGg6V0D;rt(bsgv`LUUirAz6fY}*z57y5zs14c#U^Z}e;wU=%x4Y)u88Dgy$m;+Pdi}ov00hmwu{DXg#%UxBKb|c!-Tm{o0L)#THvne-{8mIti)^DGXp;@xx`)hRB-@5fWa)0#3N%#pqc6+4Wl7XL$D{Z(3oCE8F}DVpf&F-5dqSb+S2uD@Mv4z^Z}KL?9mX3dYh>N5V|R>)K1EcS8M;7whPQKBLW9#o6d7h4;MAxD%(dlWvyvdw078Pp)H#u3%pR;$ChtfsX8*z}z=y}aLR?}{-m@q8yf9|~f4sL+S0WKG#^o`F?wy;OJX~rJ2fU8g%*>qHE3;!ye1GLb^61)DXB0=h`S>Hy!V~{jd#<-K>;4^U`LX(;xrvEr%bx&98jQTKq37no+CH>!c=5;tH1+<r)@Y!fDca6=-@3nTJf+yMSCj~(Hr#qKo%zYrGe3E5<|ik-oOuU|$>Vd~Cx*<~*c1J`H!(6CX9*oAO>p?&tBZrn_X?1zW9!QphT*unWB$TOnl^u+PB*|IZ5+-2*%g+Itr44tiRM6BoruBo0VN|T2F*hBs)!p}XiPOGX6HIx#cIr`3WZ*$)m$k2c;T_BiOEB=VPCwcqv?ftUAts!FHX))ADW=rdN)MsHx4gOH|ml4M@sXLJ@)@n_wLPY9ap~S|MMwexqLTZZqWesunZcml4WY_Gx9^0CNmiZg#tm4LI?sl04Pesa7wZnAH`B`>{zm7hw`Cs6id!16Go;jdPdHv(tMNrDS+SMu2=W&*9IxslRKA{SmfT_z5B6x_3HKbE%>^z&n;1#H!;C28ynpf@zOG_8AbdQ+O2whRw+~s@ju{6Oua6x7;K`L*SEi7LErz16Sm=tK5qmwr!po?W?NFY!$tZWDIXH{5g%|P@RfQ$?dp@w=@3tSd!<k6HrXCVv%tzt{#B_!p`$EOrvu5^?WyK#uzd6F?)j)ZIX55A%*U)4I5G93sS}k`r+<86iU(&`&PGp996m5}um*P?q&N8SIvj+Z+a*6TJr5hp6Y_{rD^A^HuPo7sySb6+ciL(E>p1?Jg_{!oO9@+nM;eLX-ILl%pnMQvv#}8jqJnePPnSG5pOf#Wr&OM?${ff3;9KmF--o0e+SmBPcM3RBOQnc_GEXZgkm1I<0;Ik7ui~+dGUo8J8;M*5lGg5?31)WT=}51t%4LcUbo7YGVjn?j?2Gs9Lvx++90eJE9F2BPkb9u-px}HLB}VpNMA0Pq5^8KI8IwnDHaS{?LkJ`S$b{qKa8(LVMkNPwMIC9EP9#YYbN%(>FzL`XJ3M!2WWHeJB*5%Yo-hu^Yj>i6hS;AT;fp`eFn3)JC6RG>zg|z?=Z)FO_{jH)T09Wjaf`;c45b2mFA%^uX-(|`rQorrlui%yY}bs9rFR4db(V(yq=PG;8=H$V*%f+HI|IVG<hWgh+f2^&);G>ZGs*49qt!=iw!N_|X(eKlS@_W7Og&~eGM~e~jGqVw#?;!5GVT>%&-q>XfM!~Js&wG7+-RXUWQDhs0zM5?lvG3qJ>#Ma-D<M5!m(ua5?Zq&w~Ej<VXC65iebj=)#=S_qgShTowrsGr&D@YR)C@K8ZJHLKCbGd2DAV%^H40RFPFp{2c8DPTKMk3R4?i(A8I&J=#B7+dV<Avml(5hXN~QPos4p^@q~^ej8Y^lYvTp}ZHK#IW2J0#`sm9irr-b(N32m0$%r^%cum-LX=%>S<n7~Tg_=L$@k{Kn&x<i~zEY~SLF{a_Q1b4#D-;t;&Mx62%7{M{-QTS6i+;Ov0{JnrQei(S*pr<q_OvvjzKe8h_TZ;U54a(V<E4BOf2df=tdsp|_%mwOuuO=+B=2*ngc)v~VHmL1I1p+>n;Mct)%4u82|Fa}(Sk%`Qk26UX+h-(>DA7FG&B-<+Z=hAUgBChwM=pjbm8|#W>c%vW!Ha49AtvDCYe$VY7^K3Vo2yrHhR(3Mail~5wb}6c@<Y%Dq+`)eo<a8oJA<FlwVc>@o-Bn7HOZ_^ExXQVkf=f&T;aDYE!W1!ev3u9$dLV;kkZtB|=aZLPF+iWLZk-lX&-;YpPHq(zx4%B02131#!@v0-?sl{g1zxGx?(`h;hL7xo4^$Jt5xmn;Cv`L3A^ZHh)biExm}wP=JuX4MuN)#gYjm<Zi02<2_kZ7g%<Hq-TpfYpGL?E_LK^n)iU3{N@v{%tk5bgV}YQFKaUK9*1bC=gOtC;T+g#0^;*}scTAQWNk={M74Hnwm}&{rV$|x$^zRz)$d~FtDNBtL@rjPZe7$f*)G%iQ(1JnDvwR)_rFjc%dz_3I*6&_o*3gn_D~EhCN+X&xVt~?F7s}B!#Y#C*9EbBJ@xz>&+Mcju7_KFoZZ#B(R5+|f%1NyI_<+nu4Xcid!05EWEsN;;oGv9kUKb0lU;G_=_bYsnI~MSfHNog^0;0*YMP&9GV|Ya`Xa$oVQ89j><lfjS^A+pZ<=(~yk}|RbK-I-6ztJ%I{o6$4<>p25JJ~p<t@?(b+n{4iGtMbGP~ExTn399{$9vA^cJNR;R4F@i{DL@)6S;@0db6O8ToW@-H>1vI*d}~FCDguS~YFe*M}4t_a#<L=Z%r=sj$Z$-Zu|=#^WHDfk1e^=FXN+j%zmSfcSs%c%xZQvgn+uo~`4PH{ifYG6tZxfy$2~9zT)kiZFhz*~3G33iI}5vd_}rxyZYTb@q->DW*p1eW%(#Q|z5t>NhY2PUrkY)_ogyT&<LgvV%X%rGIF57x1RXP`=CPp58cHhu_BucdjJP&Egd`$sR1dl2SFriHbW`+Qe8ciZR~{W060qlqM4$x}7`nWP%YZ&5yWgr5X+lq}k~P=RQNlCA$`4O=-LAH(u?x7aO%o4^}$6Y)%|asujAe$q4@1-7WBNSs92qPtk0W6<ZKY*gUp#<q9QMSu=bDwY!4nU7}m_Gh(MDyJqv9csc82*PU)1_GW^o^(}*bUtZt2ej_`)_Fbkh_+~AKqT`3_!&?{lQC^-=ieY|sKtCe~+~H>*2=pL{(SF`({;qzd(TrRayHS95_Ds0xnbU!K;jiC3+TKK1zJQA#Y4sQ?EZB4RgAS<>nl&Ew71-N#wb;^G`(*&{FQrr<Pwm0#q3Yoyh;|t0qul}`0lL$wCXb^`b$QeKg1y3e3&1Cvjrtrrd1*wh08!dy^@XRsT&bY~t=p((M=fWVY=IPqpM7ZN?@|rpY7rn&z_nDrqtv*t>)&iO&zo~>m+)b`$S0fJ$SM39L4U~iOm!nGoS(OCP8>YM;+=q%B>+alZ`KE!>pR!BGJ{`2JO9sRiU}vOB>%0=KWlS(WX+Q2$Etgd>uML!?xZTYCeb*HH)q=IUcHjk_NZHL97b<O7Z-1L@QjJ|I5%RqGC|Cq#W<!}BQG_uVpy-^@L#EA6;xyijCHP2Z_c7++Oh&*91p3}W5IZCWu{RniANr~f+GXEeVe3+cRxVL?E;7i+2PhDU`>TQCiLa9@P(dNcIVUo4eTO{4`8`wyEU(y+_*Npd=mo$5K-WhtJ2`1gVZ91zo0Bpui|+(_|?w`UwkLd61vGkP9(2nXlz66bsDW~A)d%9`z=|htxlTliwWiViF{rVy=g{q6;QC^sR?~3Ss8!Z+LN#T96y8kWvyevx)<!8C|I{-<fD}w!3T1?GIsd2GA9|}_5Max+FKynjGt+PD3*Ip();Pn#=A1|Xj?;(n(|s^=T}>>8U51E_tQ3t0&h0=7u4!3^+)ZDl;QIBa?Y^7eEdx&lN{W@2vbk2T%es%$hi}9hv#0H3;3W+96WU7`MF6sX4v(>_k2>$Hiw~N;RwU-rZOuzDAV}Otq&!<lzFY>OLatRX|CN#<y%r=@YR;byZkH2^SRvP2p_x&&QyE#B%<Tig~7LL%AuIvr5)({rMVb}hZ4@;E^!?pA&{DtPt=>$4n|ldg#H~)Mjkj-sHzm#ySqIP8@yLK`Ih|lGI<C2UzFFX9%e>7g-Wcq;J07}E7u`k4tgf8XOiw3*Z=aZosWN!!Mt#&%a;HY#K_h$Jmx7cK-r<=U0#XL`O9dv<-7Tzd_HfK5gsQU8|PFlj+eKzB^=Biq*M%y9HF`Ssg2ZWf_oTZmve;(qI=j<osaQB$^f0}Fkp$L2DlVQZ<+CeLE#n~m};ToewIOkxwh+<=S!?4Mqx-?^zgnDAf}pFO+a=mS>4G|bNe&GyuV6v6DFQT$A6s}h$Z^Omr%=VRKh@PQQnK|!dOuI4g2@e*B@9i*&1fjLqv3^;jBJlq&}rOCg2$})v-3@{zeCqnn;!zj7Yq35$<+m^!?Q@hVNYwPj}Tnb?e)gs{FBjfKYfo#m&%-jQvuJpEw-2_>iJsCVtJ3S%)8O`+l9KBcdlj?m=;ap%t#;gydjMRVd-PA8n^f)x!0YlUR&Xqjf5sfX>zy_lY<i<%qA4N)g~SrFrZ7i6Tt$oaZnMLD?siNq69z1P`SWX5G62?~wPw!J?p%5{eh1L&Bs3G3iI-EfLEg?(!&E%3h(VbB!Kyh*ui0_4{q{B9Fs@Qp$4J5$g1&=$6!;+agh^_t4QwZ3)ixMFKrb+}laAp}vs!2WKvf6D<l0Jw8?h98onmp*Xdo@c>Bxfq$Q(Lyn%j(eA&!)Ix_3Cnw&Gwc%%XWk(W5?8TddcNk%ok0?tyGXg^oxO}?_tWgZjsF^~mPNX+G22G&C@cIWnI}bHPjP|jc(X(cQvyC_$oC$e6rn0xRVrs!?dEvO}5ps>K+f&ibmHB!L5sDh^Ruu0qz#_6*PCpH7d6^}=MU}Gjk=W3hQIVPYe4|yNcUe~@4R^iE8={;uwQ@iPmv50nD9Ph`AL32hHyCq-#k7mT!8%Jp+z9zkT0T(RN}42l$nCjm#P{V_D5B}atHV3?+GW$nkSw<$zrO&$HcUCy(O&XTm`3N1+j8Qn=;Jx>8Hd%V50U$ym!mf$dtTOC@M~1S!w9I!^hMd5QeR7$$|GNk&Ep*qn);X?+jz#&0EzAsVNfd=unrq&ZVuRc6scF*3{Xl^+Y?uXTLS7eKxl*cZnqk>tf6*UfD3wwmdEO*93H$li=F4@A}s8OpFH#WGp8!g%&kU~!uJ;!W*ayxQ@_rwkpCQ)dX6pGVla^?Os|FxJXDqX6IKm>UK42+X{kg4Y{COH$<c6KZL%|SI9$%jMK1#Vwm#1%n=U4%6ZW4%(kEdJ6&bFsK^>`++=9#>`)Bp&h>YuaWLMgP5*m_q+8D6etS6tR8#X$+-1|c`Nplh57K<iX9h0Ww@o=(8C6`?>6>h~sJ~s7L#fjL^ozYuUfmJN55)WZDP@X4Zbb|-11`i#~8x06#VBz_LBfdjAwL&~0%CnV);xe1oC4Im`yqx5K(P}dVI<e|IT4SS6mGVWNN&IZ&F9Y(a#cE$6{v;l!bM-3RBnc;_(yOEQM=vUmxrHz!!FYXWOq6-%RF$8#AJTjw;G#TDrj0<?sJqf%o(jj+j;{CB#drqw9QD>b@|Buo0}~#x&}ag?nP>6K;zGh;OIG3r{K06Y5;i$D9qr%G&F*i*g*}Sl?><8{p<*wvsd7|g!hWyzJ-y_8!UaV6hL2$?_TzY?82^h;a9ixhZNX*jtwMEpm+kK~W~Dijj5-MJ<)?t7eO$z`jg@d*^fwQy?66M4HBstno4AYyqOk?!+GvT$Mirc!C}*S*^g3Xzrp3zav(#pSiCk=3Ys_R2zKuBPCDhu_wd^(F>&x(ywVh9{4sTx?+}$4kDWXp1<n+?JVNAR&v_)t-!k!?N!tzDlFzr#fmpMrSg0B*8>b=jw=xCX(38!NFv6$8_I`zEH1SZsI5GCmS`YnPxIhv2h)6C@3<}RH}gm{EKhD8($2w<ny^LZ9LZO;<U3%<v$HCnZ99fs4dHsxhDTI$d3KN97#BHczpwNau?tSMz8{vw&}?8{iaFK^L|(5g2H{X*Z&UaxmSaFka)r!FQ9K95SjQ+-(XYIpWcJ}NDx9c31l8czMWMyt^~<7)ZjZDkhytn3Oj&NpjxGCH+{Nm2>N*`jq;&%jjcY@^$5;WUo-&i7#J8&80<LfP>~t5=5`Z}irWPrv%+8?U`N^~SL`UwQ3~zXc+a`3@BO`!`<x`{T!_-ky2|b6-WNlWcwtS_udZ#w{6|R|f$FnmRgcF_217uYhiB{))rmw35u$j{5@g;k|(4n~UhGGZH6Cp-cHUJ9ECTpejs?IofR6^pe$XguWO(M!tMWSOh@@rj!+rKSYm67t0watkdo|=mr+}l+AbX5!D;->a6tYvcOI*39uDGR=LcI>e71lmK%Kp=NsN$Lr9F@ZIoR{d79Dg`4k7a8YP#XuOp^$S2`u5E~9O8x=>b8!s_|YBFDBsDs&RM&{b`&*{%Ya)%to7Z2B7MzVYxr=Vi8a1vXn&mjWG0K1L((9e*U5c9P|(*s1n<yU!(eiF;I53KQr0u*ZoC_$>#%=N+*4)suMp0uqGd01ZoR41p6v?5;f!BW<g<T<?k`ki|-VWTD?1RuA(1+8Dhh2#)%8Xw3s{?4c(-FR28bT%9pY%)R&SH*du;6Qyi9wL0AI^epU;O*pU#2bb@#hCA5pT^G))0pB6%hgQ#!bv#V~{%5a?``7Csri<cr=l6-9rg6IRF6V>R()!w5K<+1M`v;Vv)I=%K0w1qJS7uMQPvH~<(!eI3bJt<xk%CjH{s_fy@caL;Q%CJwT^oG9j+Up-?uh0bZCugV)Ej^M+8a}qsehari^xQ<`6tvdn&k<i>E4%vFYXRL0M2*m(VsR4@7y3)y5C$Getu=}{#E>@=iD0L+ve1q@4@Z3+y3Wz%i)WUIke&0ElLc$o_Xth|4h3@CIU9vGP$724F*Ggxas+^$c@}xhhyC;N@al+aC^B$IUP2xVLT5)#r^gQPnPazcJSp@%-it==7GF0{QOVoB}{WY+`I#uj}kwQ+va8~07hpoHnrY&$WnQIbNJ3?X87IJ;m2F3P$eVeE$o%76{?33-1GAK;8$y*B_cQ6P<jT@;F1q~h(UUR9lpM_XzC}0iOSBfCeie?$DL+MzhZU4YctwRmQ1J-%~C5?4YP1EPG*o(^iQMR%2a#!jO+8BhCdB?sL`r6n~n^k4iopRH%|$PpWd4`B0*;H`I@;3!4v37=H0QRF@9m3cEH)={GUsWKIdpf-Hv8ze1mSbdv(L9pt9FB^zKLD<2V9Y1GW}QTVi|+ZEA%dt95yz>tsyiH7H}+=FJU9zB-KSDJiOgA!wex$aH_VNu>nm_iSZZd9%BvV~mKXpoXR-$;D9zQ=0bGH7fD)wC(xMv4YpWi^@Lf80ngq!%{Q`;gm4&FS{&QWQ<{u9$%tDJ)z=sp&0n6{x}Ae%r@Xs`p<CsQu%xtvC;x!i_u{UJK<!&WY1wR1?@tQf7ta&`k(fM)rgbrN(9H}o3P>$PXt#$Jy9348YCf4G7q7edR}nMWW7{C#`w!qa2jwD0*0It^khfPVOXpvxTePhZeuB#K#xfbUJ3v9K_Xx6FE$ZH>!ox=$`_xTc?n^*qOnNyK9vgVTPl@obOsuTa^v-0t=bVDkN6ZXRx@Y1^|{i%mDcLMmsEZQc3xpmwilnPa<hU6M<G{M))qpbgnQJo;t6S&?nBNIY%)yTA*tr9=X2>2mwo3^SQfTM&MspLfVTb_<;p;X$@FWE0hFQZkVV+M$`D+Jb<d%$Qwa-z)Ak2W*d9j9UcZY8F3_GRt{Qw7Gco~-*Y&+C2)QW?PbC$@;G}nMC?tC{l3)H;Y%6h4;>)?zG;ugZXNT%k>l~&W5BPK(`Ccz;2-w8kNrzc)0e8lOP-&68^EvzGDZ0MI$xX%+o5d(Z2p<Hi&5#fLl%YI4KAoJ6HV@%c&XmO1q9ZCV3Ta-fD3&jvj-YzBUP`ZkuRS}UAMeEZEmfXuQA|quY4qJ}v}W7Or!nX$8--R`xp$GTs!uBDX=x?A=ca8YN+PYeY0lXcr+rQCny{!}eT}j%if(ZKzr@Z(@BKPSVW(r`vg|yRSuCw2i^TA?QJl{e<5g$@<lc1GvblYazP=0Gj3n!iw}xL{WuLI??<G*HB=Fwb+PQcaxgRA>-b!5KRi4TF+p2e%LyvVA&|{-xvT~hzw?;&CAfH=(1|6I%AGu`okG@(1$y?eV{QECue)i=iIqueTy)|7j{kT%HJC#nJ#($&`x(OK64J@pI=Y?R^#E0Qa0)fzfwcTy}a~rkd4umz6i-x7Zz$x}D;5op*KfSVZ^?^!I55t5lkL8_ZrY3MLGCS{oJG@PCRQ&lf&bQOBqz?tLq^(JS!>w+`SP&85AsyH3GbVjre6eK43KN>qXi@dqY)vIdAeevN-Gn$~(gZr>Q_rS#@p5S<nfzn*W>c1|8|UMhRNOGMy4k}>T8!uRt-v4M>N1FP@#;SLyV*v@V?LRyHq?WNRF8bN>mFlrHJJ*+?br`(7ji}2TZ$s4j99TrZS)xW=ZI()(UOZqftjBZe&s+pT>pSlMbaH3D-KG0;e!kC&e|r)++S^DM$F--U*=qwaB1J!A$aE6X$+iAl@xHuihPHAiqF1Ge+o75D{SRu6-Ht2_qE}Bzl>tH>iE$bo>rXVEzn4Ej;6NocKxS>Tw=9Atr}JxISlxDQm#vN{c`-=o))QNPYLDKoW}GchcKy=v7eOXGd`Tp<@O(PjE*R}z<qQfWR;~nllk)gQeo0q3Iil}MM|s=w=R+QqB~2T7peIp$t$7$i=}+g8gMp1DJ2%t)S1U!8kf=OdBd@&cWi4akVig`aZ-N;xmfo3!}<8&gr6fuO4ZNRYlu`MD=j2apDl`vvC<NenG@L{M^Scn%8p~&yjOpg6?U{AMH4El#16GR%<{Ia4+RZFuu)<QS0||?gHVz_l|H<$yxq4hfdEl7bzJY<G4s-{(H6dZ%L1E(v+^oA3Sa)31xHIjq;DDx!an=st<3PFEi>5o=66PO!_U@GcO|be*)0@C!ci{x7at5i-7>#J-&*XHwD36=iAe$d#DLGhf5#a=jpR|1S7(<NJH70RV)sR{i}MWTR^xiBw**(OYOmI4h@)@p39^&zp7xi3kHpr;BTvi~DL0@H#zhk6f*^h!T!yR7{`rb>dq7VAREaxVROR)>!Wv2(mLi2uD~;T(4>QBHjh%OI<_ur%(3K|b*1~47WKr$w%5-`lLOF>6Fs?1;<-=8~kRpYy7ltB*R2$P>|9USyV_P0jG<53^feXIA-D`|qyhLK?zTr8Fx1ANON+@;_gvtNlwM+1oQJ+{%uF1AW%+`L*jWR$cnz7-He|xmOZG^0ti2@#NuImhP4BE=nkR819Z!qzwJpTM9hn-x>36`tVsgZ{BU2a<5O`XbBJDuivhp=qLVyJ{+m{C8H!5D{{IJrK?{VIKacfCd-j6-sTdU56@<65CM17p-64XMO_dsr@|!ZF$#v1HsjmJi>kq%X81m5f6dCU-x25l|f7besA6g`3K%5z5#>XSxV{W<1ff6*fv6ogvv1-*248UG7a-B$@Y=I}=S`d}uG%BfTstOpDPdV$CV^-@H=DGCuth|GvKYX!DwYF+cuY=)mZ^5MOyj-<sSOXkdPZiJE_}fRfY2L*;<j?+g7ADb1;g9)Z2G;#^$)%v5{9%Rsttt?SVaE`_Az)RSNriJMyVf&poM!ZQ8kf2APYQ9`)x?q5R~cO=Ur6Chb0$y>a1H>uL{Q!=%W=?v3|`gXV_sU$=7MxXJ#fCg*?Z=+G6hN6iySkZ4N-t5=6ylO_8lJy73sWjUX8FBFbRboWH{5RANeS{zpQ07Z`Yo`t(2VzG}Y&p<JeilNklc<gHuT(uTrsTE75-M&a`);+DgIU1c19F-Khpu6nfVT0H(8ZkGJ@&or8M03Ksghp@zBaN>05!DQfYBxz*KD+>1!AuOI1;X)_1Rq=E196SLtE{xKkyA}K!5=u54PJVyysrGR)UIJ#4`z#;G9yDurp{xDQ~mh1W2tAL(8c-(VbN6NnxFf-Jfa((ZhmH8sgA}*H2dbREhp6`fvD!8q!#)U{dqTC*C~vca>AGPEDPr{?=;@Vo8{lMCMM3WV(!k_Go78Sv49cPtK?XF`xQsJ#+46M$L3^wrBP*-7@}}&`iz*R-qUu87$~X>jsAQNTeq|+`_q<g6<b{##S7`S3fr0O>j$o!1AP!!|J22zKS!)`rYQ(KhX`{kloPr<mMI{zIPYW+yg|KH?E0QxG9VGl;a{x=Cq*WL<$QgG&+KnGv-6#lv$zK$-OZ(lrSaW4dnUKVs)Wj;hrOMo$wob5l|n#zJa-X(dO{gHpgI6=(92P#movcxEgsXqFr1xP`>XjR?Tc`&iA5tPN6h^1*`JS+HmdW!~5s}wQ&vpB_}?WKMgH}|9)X)N5_BCqMlM#w!}-?%;ZO!0nS{Fww=T<Xay>AKQjzpZ05qgePQ@5`Hu~*ZU!mHpd#prOIYb%*cc=ez^5=htRFMl+PBr~K%DV@dx@Y}f*vW16vKgRc%Nh2iU7v!e1fWQ%BcMH`fzQ-u;02d^W?0KxDR5!!-j7X41!qTVR0Y9va@%Y0;CcB+joB8J!voh>!wJ7yP)EDqzkJJ24g5Q1P*3J-aPl*;XG!e)(@V6zfnnycVr@Q0V1%qkQqe!lN{RE7dtv7w_l;k=;pKNh4;(thxf%h5bvg6+*Pf?#v1%;EoUNgYW}nfs^atIU2zW`SRmDd>sv`)-FBzm65g4Ph9)_EuluM%R2}BG-fdNz3WX`H9d-oWLpv(Pu#C3bhigax+fY$Ao-N;8z{%$5?#y34-VUEzYrjoKF7w=PQ)bWE;MdG-K{AWPsSHWaV1V9T0+rmG7ls?#!yAcAifZHwcu*3O1q02YM+M8O8qYw1=<&#??7Np}sC@JB^11pwPs6?1E%%zjVLF7sR{2z5EBk|nB!Q=zUMKfZanP)cvm3^Nf7x@M96zi@=2Iv;T>l)?iOZI}eivqmJX-gBJP~fqA2cuI9IN>HvnxO;WLJ3S#^BNw#KJ+G661`wX9BzY*f3f;Jf_zVWr#Lj2U0{^yE#(&byN_&dsD-kUex)aoyP1O#77Q=OWA3p4;J!)Vw6VN$qB3w@FY2l<(fqDSsKoBE{O1|Keh)9RNl?!J9UlZ%3$V+BZ4y{a9+TtN+*wDaW>5cu}*cvBi~bFdmsd_ySrv5x4zH|jbS7xp&Yn%1nO5iEl7=+NTKvL{Z9HiGicE$LMpJ?M*noTF+X4L_Od6B&h+}-YK>HTq+EQXZ59YLu~(gCdM0qQwX=0#M796Awq9?vaLY)Or%-t|kx!>rY$q-_b4<~#WWWi);gYI-6cVl~5CXxSnW#Qros7KVg6rn>QkQV^L6NT~!@mJj0uC&iOr0qvd7sFmc+|2RDl%#I+aZYBa3!5Z%>trzTh`yE@n(TfB#-d32z3`2nb}ToaE>E~`zCD(oFdqR<8*bxp1s|uojIL^E0|@|R=_ATVhubbKH;tHR?%z5gcpUQI8I+MT(Lis_PyN_Z*^G0C^r^`m(hi}Lsy^{g*GdcMdySzkh<{JK}KB>XVNm!t2TEr#8_oRD(--|FnsqSoZKR8C@VJUjtsw8M-oi*&lEc0<fpe)05??D2T}X&Q5w7>u8JUx6gA2}^!?se&PgYZ;JtJMzJF)<-W5y3ti#!S(5Sznj$<!aUkN>^3Ai;1t}8`tf~u~)nBwP9$}KtTLf$X!1w*koNq@U`aAQc+PBEaS);EvDON8^sd$$5qR-<>mR+CMP=UMT!CQZP4!!za5Y2N|Xjg922g5xvZ#jCM+JTG>dc&WC>PvjgYnp5Er3Qov!`EUXr&a{C%N-AZrkg1r<RV1Bfh8KGt#UQZ%zepfi?rb~}8}})^B7d}@fdbJy`~X-{mbY_`orP#LA0*I&YAXe;1ZqO}c-fM9B}2~Tn{?YZM@tLv&6N=5phGh}TP{J<A~mb6k~tw{)d{T<w}Ig+@>`)C%dE+R2_?yf^6)&#p0Tx2xJ7!U70Q0*TY9h&iQXAy@UfzZvW7}NHhzr;+gAsl-`sik0=iw%%}p7)*I1>^4!}{)j4pCE^6JQ)%%cf-=#DV$1kC{Wt(dbEwWL)IVUuP8P(4mIUU9bGH2&m?3|6-+9pg1vF-*WovL99&5i_MCri@%5UB9?*Loodd-~x^A2b&49tHzTxSh$_0(`s2AD;5h2X=Kc()u4Jr-0xDhEFX->f7#NI98t98Z0RMa+%;5SPlo5J!W(sdhB(?K=S^pXCEbVwH)D5_$074LwuzE}O4V*$M>wj<TA*b?v4G3>Sy-f=DylN<vN6Jmr81jSWW@!8DZbqsd^~Lg=g?jv2rBFcZBzawN&hRtsiV5w+(v}MT&z*|5UL3E!M%QUv17*nplTVfZ*U&rd;G0ChreZ`XBPKAGn;wl)#5X+7oRy5<whqDx81%xg@zrjZ@vkwlRJ|nzu8f{GnRUCFAJ6QN#E^KZZ`}v!S@1kM8J?d8+BsFg@jpZQQk5*FYN5UNd-8nrXwoHfw~N}Chqx?@!O@!<rzanu$@iKmg0jUeTT`S@k=Zx>|D7sSo>h-@+RvD1D|wqHtJ|pyVP__d)lLNvN3zEBq64fQ!a9Ybd>QxH-a90RJ}CaorVU=Hm_D*nsAA00qM4Yb#k#7!D1MfBLKn1O%}atl-N8#h#GEOe6;!N%!)@;#dthFw@R_iY<M$<AchaRLlx1f?$P}XXkuwm4*J}4==3JPLqi2<=sB`Ey>}(Eve+=+<<+~vl?!Y+vEPZ5$8L!7YIX4YpXVYY-Z|;^ZagBfBzo7t5s(ae?<PCQISQ6%QUdU20yiw6Zspj9@i4aYuVT{6Gp3tESbO6Lk||!sK(c%GFHT5^fhA%U%`+FRkaMuOimsq{@#<gR`!)PBQC`i$KL^UIxyT{gVj*A7jX~wi@DtOObbleg3Ws>aAr$iPr9xhV5v8cdZ0}<QR4-V|D3NTXA>})Mti?<;Mlo-^0u&;hRS>rtq8x>p&wi)9Sy2sw_CL<ZfI!FOe3|Gp3?iGhro1dSK3@-qWR>-m4Z_HXmYyY$v0YLhB=qK8m?_0F1rccx#N9itrWxJ)l!9DsBMw&7O#}}uQ8>?FI*C(_`4-&&OjVhqmS#X-Yh0#8oWhtLH=T*t;m>^e80EGj4o{(KPHNGR2b2I+CVZwC7#j#=Eazx=%D5ZWtB0mc0Dc3yd4p7(7f(bgNd3DQ46?Zw^M4(R(mrv{qD*#6>3t-T45q5tMkMHLZJa%?Vti0psGo-?JpZ}GTMN%q;(K19@?@vpZM0{5B|M3;3o3-77E^Xa`bsW_*{?!RO3$ZTN+|7$$}}!*hK(g`OOxCy;UX!{;>6uwIr`&Mxp1`~S;h)wAOuF<S(QxQG`5cEz$RUVZR00CNgAh}dklJnn9B}eUoFngR?kaAIX!E|P!DN~aLN6J7>6PP6SR=?{lalG`Mz+H3*NX5S(@BEC5~~nM4HGLxIY1R3Z24FBse}!aEL3!JiKqjN3&WxB}im)RFDEJgZdqVi1rY%fQxcY)_@4$oId?QoG==AJgeYdA`eh}NsB&UEMcqso?;I)!w#}~EuV~vL2zB^F@7^Xj4_;+1HG+b(B3UXkdg$%qS_$Ek`6ytJo!q!x6p5QPN|z9w)ywnX7(ifhi<_q+Q11=GodrYS>(yLV#aq)l9ae8>}Fwe!_5I@%05d`JSxt{nc4B>@pf%VL(J&Mm|OX16Z54fx{alNTVve&8=30QHoE=u?nZn%gMLYjbcUWE>%+@8#ZztY&K<O`{Avw@m3H3ydgt1g1hurbo;bs0c5YnTd3T-RQc24^_;`cV#%nh~(4>?{pM6MD=KHq>8<z$jt&_K*=pxAXe{lOsZafjGyXT9P&KiS57Agh~E7MKvK2{odACp95hI!$d6a^S{x^1i(6*ZE#JgF#?P=x5<z4lVKRyRtC_L-kcvDL{Wjfk68WK!HDggj~>*LKg7^4hZ3{Iose>Oq5Gs&ck79X=+sKmJf4vWzs#jS;97s>|u$LOI46iqYX|sZ%lqtsV<s<JiXRczv;f=1@g^QJjp~0VMENB)v7lbVC(3M-jtC0<Q>6ZWK&>`4*fGHliTuEl)B2&BfuyhuT#$xud#qn(cNINe90P6QA>TlGrfC+r!#X{0ycGq&4oXWd@Yj1w%L>oFucFo-!}k(%G)`D~S>nMLF3V?^|<XGO$fC0@#=c?K~_&IA4AJ=<B=s@^wLQ)d-cviNrRNu4`xZz+$KXRzH6SYXwO$Vg!M!B^hko!VYm)BkNk%N3|M|=3>XwBPWiq4b<Buj<D8-8YkNCDNN9icDRjD%E@H<Z5X5iUs_NJOO|@|F09FO(eU2Ca)9u7|6D(ESuIy_`f;Y->}26=lb1#$yTlsHTt<F?dU68#{f^aNwt?NlwM4ee9=H}26!k)qyBjIsfAhiMvm2T}({u9mOLE-VAXaz(gQK~|m3dVeJJh!ZUu`3(2qI^~DIh?mXtwxj>(SPQK&&|OylOlXFV^7@AiJC5ReH4PjNZ1~b=wQ|R!LPGM_}3t-j;Mr<A|a@HWyWf?|lIC<)@<g@iU9h%vLxf&1y9E*4uCXkEvs)D^ve?I_EKJ-6*hP{0M(O$OjdSfYZZN6A*4d+Ih|{2D+h+BXTJMiC*7QNK0mH1Ak@JcRV0ISHg1*C!1Br^h_jts3CJ-N(!h`Q;JNs>dUZ2=#bD2Gt~KXWP#FRZ(X=m6>_#_aBP8$MGt%u9lSJ4c3vy$aFL<W#ikNDe2T~zwOM@7==>O`;h4!pHtLuR&qq;DT35RV=z)wST!T$Ap7GQ!qS=CXDwBz&G}0)e8gcD1lUDbDR;*1txP1v><8J>#rUM9qssVBDx6L?i0E{ARUSX>AlGVXRugw84g#9z?*Y?q^L)3zt6CXQ^_><OOKHac65|e_z6M&fjVNjOCTOTHejRWXAE|tWWiX7>0+=A8zA0%o@+C@ot2J$J8eUYC{1DV28I5f+n+)3O)sBfzLUkHgdcptj>`|sE{=*|EJfGpBIp;LKgz<~m2qIagG<X4v5DwH(qImJ9QKi-AStr%QxHM00JePz#*=Vb59Qoqq0$LOpH&2wXFBo$eO2Vw#4G8ju~L;^SQ2a>A>4;1$HPg<gwr!~pNPTIAfnSa00j_p4+S@H$XscZ2J>7bX^&FANIp0Tq4o^gu1%D>1_3A2Q+76#LmJ4jBI5OJJjM4D_1nzT>qj}aaP)_gJ63lXV}KrVJ3PFd+mmSIS47b`I+zuKt=^`;C3AV*{v(WFc0e?%gy#)dGv%}Q1*k?0|`3`N%Xsk3#7I*RM~>nI?2tY8AcQw4z%@NG*!V6c{t%EF(98xzRL{-^PWu-y_86y2CW&%RcJ-C`2xN!dcWgrz!DA*BQ-iji&3*&ub;gE`4@nv~aglH(YxIPKt9|3*c{m5X-1_TlEAlSnZE6VL=l66eL6gLi*!M&Q|HH~&mnx;hkZ@caLT5iglXf7%{=vE?Tx1|AV~1HzwZdicdJ=-#9Hsz$n|F|)qBH2mgwx;yaAdzYk?k>WWyj)cUG+{pHJL8vdBTN7?0W$Ge}VVO7^n7+Vm#TtoS^%Wq5?ozGaI9nH7JEto72ibKj7(DpfP}dnGjBjcj-=aL>QB#Pc<cpCFO>S^93Kz{y?oRaSU%}fL&cq&e4t-K3rAs=Ywk^KV!KCtRx!OP%_T!QUic`V|^=`27<{I5aIE{NXxQ=FXyL5;vQ9fIRaM#w!PEc`RJ+^efsMR26L9OG6jn?q*fP#rtA#hZ~?#B$LjXoddHFTk9R_2zVclBOCndIHRtkfmp@af=r;0&F4Zj#AabyS*K>`()(C3Ez?f{A61?qa`NSII&bJ26jsMUsx$W76MH{v#E%H;ym0@SjoNvc_#65oS>898BYxN)<O+qksM}jFGAe*@Sw&@mksAR%V@?l(R-oN-pH4rL@Qgo7d&-kBa>Th?k99NYnE`7s_s@;w8vyU1yFo9hy|f%qeO2aOacvhUj}#961Bvbv4jyV$eo6Dz510e-ZhOfZnB!sUD}*sPyYq*a<SLbX)T#o{Z~;+byey%zo-VTJ#BQVWwGMEXgORY(*YA&Zd0H#21#5O`d7jOZ$#wYXiu!c(n+J8=Qm`u5W=WCueWQ1$ZUh{6~L6kKs}25t0oX?9E6?!^Xd+9+GE^gb?a-3SM-tV==l3hm(808P&hJ`e^e)`sw)nPq*-y^Hd31O_{GzAUMbeyRd^QrF7a>h19*0(ln5V0r`Q>)-jS86Z4g#C>C=A-6U#f8qL`nMiYwzPn0~W%vR6$umaE(yf+mgtf35bC6=COb2@W1DXI=h!zVgf7==zD>!Z+A%<bfHOQQ?B+NXJ!aw=GlN3ucJ+|KkwOs@fF9Bl_Z1-uB(BZXP!z{9K6qr}HB|0C8=x2T;S$c!xWnVYQPGjZ=wIqL=8m$^zWidR<c6TjPDmKAYKxzefwn~z^8@pq_YE~e3}q4h~<Vy2Gi=BXH!T8Q(K<CuhtsD(<OCS0)5MGOC_V~WptOw-zL_p8kkx;aWaj(m$3pb{omM<4c$Yni-Y^{FML`YNh!{i-dSlM#hG%rqYPSf42g+~~V=k#fttf_Wt~EA+MfjaI)t56dNO@8h=jm2<_h*;W5`pfVmLTCMo>`HsqYAS09yAtVpnI3!<>)fDAOr=XOI-jRAe^b?G@rjWW2StL7|iV$^#met2T#*aUxSpr>DsR{1>7|awJZ%F@Uzy#1H<`9GxDo*~1Zre1eFCht7p2^dZhzi=717ra;U4L2s7)=V4w&dGw!7;X5o`s8fqe)hiSbm>h!Z1p6PaB0~5*%Q3*u14_XL{712^WQj=I30Ziy3^8Rxp`FB3gVV<=r(xZcAXF@w2iwVwx(-tyI?^L1rA4ebg;MqIZ2Za6|#3mw*Dtal`S_KiMCDrP1p&tLMp0e-ADlAzwe}nA(MJzj^BP)Z3M*S6-v++eP)Y<IU=PkAVy3=-1r;^)K*o?9*#KbZH^eeoEt|(m^6nn`U*}FKbwi?8##o(4CE*o|~y3s8^#v;v&`L1T|^WQPNpBmD~o8RFBNPa5&hY)KYjGiEoU!TunL-HNdcODgC@iT&|%CP2>X5DR6kMQ^wp&>mbRINyDIiLL=c&1x5X1sDeh6*WYa+<O#)CVqhRzg~?q00Ve9R^nQa6KgggKV{qvTA$qVyoz&eAeEkXS1alr8wOcYW|0p#N+Em}pxki&?<XFIP9PUIiC&AeC+9wfL{F&t_M2~p!)rUDiXP0fnJW+pI92?#md{6)N>DA#)D2molo{l6=5_LYeKh(PUtXV@WsKZY;DRs|puKvrT?MsN?X7+&eMDN_)`Sc39sXag+^4nL$$}sqHGd5b-bv+Y^D&?+Cqr&1UxE9sFrWZJTZ@5AEA9j9qcjww2!^*%n77}liS1Qca=UawxUxYlep1fz`jF}=|W^jX|d<7~7mt*kFC-@hE3XwX^znT~hR3;$=Z_i0OXCVynnc_t3US3hhOWG3-;SUkiaw-j~`IaTQR~xglNM$jB*;0xa;w{J$tF7}{m1)bb-w+48oJv5ioo}=GxBv{m46yglH|+rc+uXMQ^PNj!LYqWJr|YBb3+SHz$ps-7LH`+d$d6W&OkSi%{q_=8woLW4YF}S?;rIG{yL&!s9)8A&n)8%nP=k`TRQm>I`zup#9ew-s>r-!>uDmjJ`siyXPN^GJBuaSO6UY1(PK_4)Gs&q=&&y72mK_?cIX$ac?n#_3e^-<&pC)PfP`z3D&RCR1ILM7_xhN*4N0x?!TV^9G?Ub?LCQA=5xO_-;(d7RABE*3iBa!6$3_4C#peKwv-1K6#(W>BC+ewvOE&C0sg;K7B2rR+OM)4wr4<KhI{`P3|6S6MQ>6v}>^&c=s_agj<IQ~0#iS*$=(9p*pX8!Wtuhq7}Ul~;~$0o3AgN?iFyb=afH@C@NF8J=|kUBQLg!=4;@KqNZA%HERJ}}}|X)o|3uF0s<&YI~j5vAfiMO1e(=!N?ElEAKXi~5VWju=zWO@weq{_X~7RQkzel8_(v$bJ^v-p2^h98e`nkISV}=&cN(>?{Eg!5_CZHzh(cRaEZ$kJS8((6UJ1l$OOjHd2tEU`k(W%{G9EfyBDMfC0Eido{)nc@taPv&P2SN5)Wv?EQ#!Yli$?`1K!#A8*l4<9{#RfYXKcn{nEV-gPw7BI58Sute6B@I_f4N@|6Xa3tYb3dMxoE;aEUj&cA>ll4SL9JiaZajU*;@S1jMY8-VSybZEYAUD~vpJ9bbY{*ItOT-0V((-^EwkxY&!6KXt%)Z!B)4kG)^`&{18|H~-mk=kLi$!HSAsaFlEW>X}L}{y2m!B1>zuJ#z-wHR!8)G%|=>Gcf+fPt;g0T~*XcaWYk8Z)bKHB_{r*)s3)d+!-oDa9Y*M~`m{p|*b+uj%DFjQJ)BYU8Mj3TkRObtv_(O442Nu9}!MdL~-Ro8bK&vYR`%5pUG)y~#aj<_AWF)@451C!1-O_YT1=an!i8sk!nR3RQ)vn(a0l5L?dWB-C*!BILw^`t0~Eo+)ffOPdP_}U7p%inYNA!CMwG&CHIHW_+X3I`?z<yCGbq$mhUms+$(X^|s>9XT^B#ZoIGV8U%8S9GhHQ>XV0t15zdqN&^CuwQ!U)|yQOOm$On*?hq4ojNC>In7PBJDl5i^yq+V(Nb6CvN-KyvuG6)&L96KTSPt)f{b$S%F$RhdU#*<tkk0~%kL_YxOK{?xOTZ&e<4RfgnE(;`wmj#QOmc_Z*)AQ3G!CdC&FY=4-{RcVo9l?sTykB^)%5(y&UvOV+VC(hThoIEi<7zttxd|O3R0Q+9RXU^eo$#iP(?+_!KFD@DFNwmlemg##TbBY-vp{C|!xMG@MIaYY4K#8<&b$ECvRj3nd`*riK-<u;F4M9{k%qw0iZTt&k0@=AMmYORd?qisUw8+YyHqS5@G)XB&MlC!icamJEsyJZFSt5;N5vKD4T!QWBo!Qba)0>^9$UZ1N-o^{fl$9?q$SR(rWsT1l6yS0}~b?FmTA^d87vp)H=CDkqsN&xB81Db_$@ZnT^gd<?6-d_Y<5Rp&K~kFwqezw_6z-twfQZ9CQDAmo#(y$TZLo8f}b;x{Q$RT~-{LOsAJ*w9Kit^}rqeYx62r$+_<WaceU*0MN~jAThV1FMIwt0?*zf*hxves%AP6Z!I!*tY#`8@@Z~ovXJIKB+9Vs%POK2*p<?Qe2OsIqS39H^tKg5Qd!XFsm%;bX4hd+6sO0i4tn4-0W&6RGZC8ty%5$Dl^rV8Gy-tGjg?Yay}DO00&n#rX&7qHYyjh@E1@k$ZQQ|1q6A5HhUxSH?p)16c0~VAU~~iFSc~5c12^>6P*%mGyEeJZ4Mn@R2)7Hft`2NU(-FUp_G~8JIl0LqFlm$+0&}hx#AVOQCq0cxU|=c%HORL)=Aqy`ShIkcF)(ZMZ<3yf?Z5B`c^}YaeM*eNT{67Hy<Dph1`K)i(T6=bF%aIL4;f%e)c<%mF{g1KZA?={Re})TNFd`(Vub($n=Y!o8GR<e(>-<NLg^t5+F~?ZSy<N9`KVEmcmT;+ZTpc?@&omsGxi9CPLH=ez%<&e!ltWPg_~W(SfFEC{PI_Sz^m19S3_MR_a{Pc}SL<m&ODclEo^i6%M&rkIZIO*Dhw><~KG^ENNXm#Y-Ah>;@2M_)wV@nQ5zZxJWTdf#Rl>$+A(1=T}g8Vo468kVSb7ED6gBu_Qb|%>X;q9z{5^+lrTjgCyMcLh0mdt<F+EK?Zz%so8IwXte65wSgl_u@=GcK<Cpf@=Bm6h2Q^tc=bztTC63-jf7?K$)lZ46SZU@&Z7rcXQoX~xpJMg*l&A5-K8w4Xd1&w#(U5V@SC6XBl0{%#)Qwc5X=QA@+6xxoe@2j@61kDWu3F`-n9fLz*BeZMIS&H+V=8GrMz*SFyuZGeRk{GW1m|tCQf}hwCv_;i@NXTgGXB!mU7|Iz3)&GFyU?0E`NC6q+6vJqAJASsHun!i;^c0wHNp<QeRfGWbrXX!}@ZnWH`d7)A46f2eC}PIp;x$VPYPnSWFd9BqiC18^wrCI}2;t|F0(kLU`a$?P<t+xa+uU5pp{Bu0nw|Nuf`T#z`V69#A56ea`sEf8OStIMQ@HEh*zu9EfRho+6Sg$NAWCC^TjdXcU{ld8{voj-$t!#@Hg-$D|-lBLbq^tj||#=hMA2M|f!$${J8>7cXOi0nxafB<B5dJ-b+6Y<JIB)ajc#=o~9cdnLlOplfK)h#Y<_93jiyAu%r`HV(>#b4wyTcg;L)qT#3{07<kR^DWBTEY}_F&4Df;@83@fk&5KTEd+nQxh>htENn(YUnVXw6h8#qa^spAN9y?M_`pZ31c(ppB|Wq7@Q3&1n|M^4ZYaploq;@lF6N27<YHDTfW%$SRb~*q27TrDo@0BkB|dBH!Splz0I_a$W{#v9Jvv2Ee^8YELZhCGv6K(EgNZjVQ?GUaE?f5*uc1O1tO=bl4X@ul`}5{<j-IpESOlTAi#VPY3Z|?qR$<<Ot5KIs#>Y8IO;*<`9e^87zdbis8b5r<@BBm{%QaGw+~?)nxsYSoV`kF{z)__p#P*U;zq#-;@7Xbml`@i8|MikkA3l_i4;}Vn&nz6RFoQi`T0!dQYa@<wDc88D7Dt`7a-;?jQrpYZ6Nql}V+PIZ3&`2@L4My)uJWR2DNR3#Dy+cBd}9f+fr9EY&@s>3`t1>Vvt4)v_1yH=0+G6wY-`N%t#@{EygYdTMKBzqw*-_6hh;K9-lb|!YFWip7@UzNpB&ukU7K~%V&JVbCVbr(Vc-_=a)vXcL}KWA9c0&<1<>Uj!j1u(9k#K_vB>lArmz|ize-Vmf_>82ManX$ohtGe81{0SN|epC$slug+CB2~7CTmqIF(Y%_AV-udrJ5fa!LWjOad$n>uKVpW82B7<KZTsO!|;~IB@?J7ggnv!O4jcWQk6FKH4`f4nO@e71pqc+44@n&eqxTOb*jDv&1C>kI71p!`E{gIzW?ViFG3wvIJD%@b{Hh$)96|8e5HG{FrmRnhxTRd9?n0t0sqQ;(GJ{8;)+WZkug;y3cN$H5Vmkb1c0+VGU<fQVwRj=`5@mw5QX@_O1#00mH{^Vi)q(DltQW!41_wHmnG@M1$>PMA?!}u7~N;{OB>I9#4#S_#qp+cXHl%J>Lb{RE50iW|lC?5S_VvR({U|S2dI`!xG{j^M<yZ6Ww4OSK?Q!juGs9FN?j2lP=TH?IE!xUunKq7N;YuDb~D2&x>hVNsj1zq)okz9>OofHLgBOAI{ct<w<8E)4;HesrJmL^jI*Yds!Lobn!sG?3GGzHfdZkM!bjWdK^3~e<d*tBRgt_DG=c)cOdh^Y(C$`X+4Folyo+})akfN7Oec#$lArno@!^d`blcOk@KLtg(!EJ9;w%Em1y{L_4+JA5>Zoe$|f0=Ps^x-O3jfpYrL&>QGsE9zzH=<3KQCv4k5uYj76DfjK^V)Ul;UKNup26)79rEsuM4eFp8~|D7sDIc|ZL^;qXMhZoU0<L%*FkaQM){x`$RNxIR2&NnGM-fsJYRf+l#w2g#2X!Jr_i!E0kPI1&8(!tx?awzgpDgj*1OAVkA>zuh@eKU;6&cGf``wo0~|@ZfO0EG*PnPU2X~duQiQlWz-z6<rF#AEW(+a*bIu`%{q8P%D*|gLe{B6_m0(rzJ`F7LmdW*fZbd>1Bj0n|@=LvMdF^@-$*`jvV1XQRGf8RGvaW2UDg8r%8+o+2qe)23?t?u@e3nm}IAt6t`2XbDlzRS#9ZDP8^`wz$&o+1vg25V&A@f%7bTJLYL5PbCa$9sFYe~O&2`>{3dysex@Ky5l8UKg~8|RF<BJ_*HmkgBoIpHTYU7V&A~f26as=BCPnc`>RXck3L3+krscX%_aG8}N>k(PP^E^ZhAtsLB)ah%iRr*R+)FdrZuFDh7y%8Ef|yF{y%C!+mFPBBnv1d`B6Ic@mc5n#sloY8R~NMk<N(5|7>j@E`#-)K!|x>gWeLO<scy<mek1V#>*PVLAXES{F0id!^`U+qpNmjpJY>KPWwN3Y)D;A?9o$?Se!QjepveyW#hUp!M`7$**)hSQ4c$d$)%UpstOA4D1g*i?L@5G+B1+PT)s}kw_M%>D)(NK0rQ6nAquc98GCT8up*v1O^xE?C`ynB{^lnoQHaYV%N$})8F(-rYc_BM^|7tEXk)N2zJlb5xz;9HwtbdLfW$+JbQZ_4j;9HxGu{;v<|GqJ39o=-?O<T;YB>vY(RIB@F&6no2BsS(TH~fjPHU20WzQrRQwecG|1?E>9gnWe%B+_4UXCQd6QQSc*(Jc^_%wInIz4E=;x-j_SZV-<VojrP`6&q^=r?$5mW#Ky<Mns%&Um8+LvB&N%BDp7`eE|Ms<TwyFjlbohqL5Pk2SP;=IFwQV8pYhm@`}_6I7w<-&>z$C*4Z9rwH^-tNq4Bb$5dWGrxoq@D7@d$7FtJ{J?jZ7oO!;4<HLNKl2~E}OTK{)G(I*m?TNjy`ebj9bXh6Q*6SSv=(NEa;0@gMtVuzaS-zqQuz~XyeYJ99(<`j(DpJol6eTLsKQVjKlH(L75aHd(l!-3B3L0kBa0n%QH6w2xjJBWsyD3WO!mwuMJ2+KqeH*b}-j;fzm9SIriOw>KHE%k!&<iOgtaWz*ZEVq9`REv2buByi-GkgH)??#vrg0w$Tu-9Wk<)#<;m7FjGY~Lw4!Vu1uRZ1+LzbY%KjYoWDCoo~sdrXrCZ>K%YrQ5yyLxRg1X~NE%5Wg7ie|8%8pxAuS5$zDq#rG2UYvO;8q-zOg{hVsi(Y&VUXA#AwYN~|)|-v`94z%Y7fptlj#b1sHWA$V@=fUr!dl)YnEiJ@7{2=p^n^p?%6AxfSW@bJvbOWdRnvp>?tj1#vMaS|>Ihym+e`hZygJ;vlo?*TM3MHFzgBK_j#Mn*n>i-{E2Yz-?#oitx_ppJ=rCsO$(pvT$N|ln&kQ%eD@yj;EL?ncF5b<dRKQPg1VGGxz%zMp@#@3-!)xCG^%B1F!~2vs7tUonz<d<ljFJdj_2rN_s0r7}Hz+MaE#(gw^0vT60~>^_D7E<6XVJl86c#Slx2c(xy+E0N6Yd4Me?YBL&Fzocl}R_Wdk6cNIja`eV%j>T$X+q=ure0)dz=?)cFUn@G6wnAW$FgwrYQ*XX`6qU8DV)>xTwVr%L(usYepn3qIk4(<-s=>cGfmUr=8?wk9=;e2!&VDSga;$J}TtZT$;{C?YTL0uDEzL%Ej4exn5nsL@L+5%l_x}{P>|9J=Mm3-g)#4rnrqL#}Vv8C_4cqlOvd~GxCv@NaaY4irxozZTivIchNBwQ%1sRKQY+c#4n}c2SjjJJJaq~I&drK)AtVK^Kk_K0q&U{USE53?@JofA$)v@AM>Z_G3Ats3UOZEy#K-Q{W~K+IM=OfZz_9yFe`<eIjb;B_L%?k`oS#TUccJT*#rO2>qka?Q`mB+-mRgn1-@FqUgw{|Ru0g3pW#8`7@xtWtkZ#}1xvvpf#nXvABWW+g$ZnHg8wuEf;-jP0!Z~hG*-8=(a{96MZqcyjYm36Lpj@GRIM&F`2C&X$Be!ITlP1iL(YJr99&$J^GZ$u@?L@>mu|4!8`JhcF>rkiL}0=y{@o2F6HAow1s_5=K0S5x*sD`-S58d*XzD}-`N-I`y_POWMK*eQJjvFZ9sX)#@CBSxn_oifxn!i=JIZp(>~itp{R#O0!9^1G*BDXfn+uqw4j=py{<^#M=-$Og_u#nu`7d;QdXjdITBICUpI+Iy`anD4gS>YA(%_dj)VxuqBLa`(-GXR8B;x&vuFadjHhkOT>10>N&aUxCehioR?(lQqJU1@kt$29v2HZ}NQ@nR|aBoe;5PbX}IEtNXTNFTWYmG9(BryZrPdMIVX^t{`D0-kqZf?OdXkd8z64o4Se(b?}lGt<k*5J3_8iQ%hRAA!)PlrCu)`0^qHd^)BN^hajiDGxdm_l1*Zw+(oM$+B}#?VLo3Zf4mJQNj$T@{gXGY4RGAKpI%t0Vm<tMx?w;r%1@e_|yE+2I7r@h=%npR;)pDW_jytxwXbxT|Ci8f_M0W>-{UwtC*|1*WI??VZdam6w-lpnZSv&c@(2P7+j~km?RsiO{y!>eXvTdk2QsH&MD`<|{26!Rm45VCdcRhmx+fm*6P1Ch1@@YN$N8e3!DfFo;wEw#UQ!2b{?}3=>zt*;A}I)NS%EG1p>kom4pz5W*Zm+J_}#-ayS44nflg^YEV+^7IjVYMbq4e{!J}XiLB+xfNbr7@RsU3KOycVJJ{d5iF2yfr){?lk-PoA0w6#7iD+s16%}fS6N#DqhWM}4k9$IZwx;F18%~>dmqs=VH6<v|B)nqnh9D#6tnG>A%U8C$xX(;KyUf=JA>O-b}l|J_>|#aY9WFd*a;tR4Zpl<1q@O9bRW5RWw3E8WBEnv1cEmRrr`pO@!q@aDEkYObGtL=ocK}F2bYCrM=;OKe_r>PXHGbh;=ssv)@~>xg3HO7&<?_kr8D)xJO2hnv8~T<W>^|ARDs^m5~c>jVh~OACf>M4vFWHs;HPvI8g8s3+7_&pQVhI%6NQW9TqQGyJtZmv;@^L%JK?cU_%>;v$n_SHHerrRYWw0pH@6LPl=upsISkVx3(eMWW1Hsu<1M2PoFXjH2X`V|fyYIRxsjO;U69K-4W#JUHb|2tF17BgI3t_T`W^FtG|vdwke6>^mI`Q_@c8JWnlxsgt%=OkZ_m#+>$r%em1mz_StycpnE289QpjrTvI3ST6A@Y-7_>pxoWQ!tb8{T@DCyth_>@_<mnb(0rzK|C8R4@I8?xIjDQ|Ukqu*F3Iqrr`B5`c>3QeB`8TnwH6L+ARDmIh>3OSL4!NFH+YJrmoLtfVG@I4Tf)^^@U`df$VOpZ)Mn^y-Ht_UMc<dr0!k}Zo|yF}@sZrtLaLq->{unJT1fCzc&C`4c<gRj1h?O3~5;o|a+v11fPz*6XAn0OJH7R5MnH&8W9+h+6XqyKZk%i)G$yfpu`j_vO3KXj`d@!g=6GknUZoN>3Ub=%Em>EtQ;_h`3HcU$^{i2^H;TRnv;a+{4-3#lRT5ws|S-ujKG=Wd6%TwF-{gg(71tCO82`e&wnjzE$o847qMnpx_d_lX;C!{SBrY}IoNF!C>up&Y3^o~`$4=-^2P6m{cqQUs!X?Qc;#jn*})rj2LX=TK$^Q=OGg9*6(RL_oP5cV7ke<0JZ_V~d|v8wa}tn=-JDvtf^trw>*SRSzGTjQIOFuNVU8z#0<|s-Gvc1NeH-`A^=PxA{y`&1YVIBlxpiI(e+UIMc@I^8F1|U(iQE2WgvM<nV*~`Pfig<ciD6jf)+Guy(j@s67p}%L-9$xwH(Gtt|J!dO&JcJq|$S+KIQ*Ym`<UorUu;!6s!JNsK!CjljpmTLh<cnY=0KyNz6l5khitKIDl(bEkSrA3Da=to=lVx&uk{JVm0p7)YeJ7{}gz?ex^!uN|$NIQsI`iBmM(+@zi`=xR??zLUGnhN&6mG36$g$NBi%Lx1rnp*Os3ak~o27@u(W(&$H%`Em-L2L7-*Q}$JO^x9bPdZX1?Tv`N<)IXD*IF$FlytfV~E$(43=0I5S=md=-pK)hZmZaSxHd3P9EQxWm#8@bHwWXaaiD^zV&nzdAz0AbYmdtiS1}>H`PXgW2$GmkPP{_gLiOUC>ZJ7F!JOCtd7>QWQe<wL)t#eT!v2A_;au@>u!rg@xBM47hU;qG;%P((X8ZY>VGb5&*lg>y2j5c{OlG~b7#8u>(gqj(ghBM4y`Yc+aSiE$VVH;h!NI*;k$OQNbh^PEiDR~2bCK4qrxb+##ADC6`+h!h<5bWGZLX6m4JVy?AzyUNA##}3_dg75W)>20r)}zC&=va^fLk}c<&|Pz4Jd?!FOyBmX5Y3q6MY=m)zD0N22kY#)!8*h(LMZs~gUq9Uf1oZVSoqo%Liy4nJ>R30F@DoEt>aIty<7r9Xi~D_>T)3EmH1tmLxxHL*TG$uLobOwvWY2|v#(4YKl=A4PFEB|gJ(Wx*=<72F}MzR_|rzoYXMhY!T^OVFs;0o7|IwnwC9gBOe1Nh0ycy6qfaBCK<JKmxMrbOBlZGuX?rKF+Ov~x#)gk1MQIxu2B{w=R0O@;`z0MPVr1~Mi7<-2Cf=?Sn0V7lECY{}BaL%D6lnl~QM%+~iXuOBB#SHPr^F{dKar2&|89~uW!YM$%DqyS=q85WW7rC@kZ_Cxm3;S?*LSYp7=HSt>$9M!J?Dkbl+=QXS5<x1fzo5{L+S`OX2gM1w-ge51QyAZA@L~*{7!*PBj{X4aCMAc!Uq{Ez&=k@ez7>eDCU%?TUgI>Tb+?Mo-_r^j0p3a&X*@=G2t2K`;iF0tOK!ZK(bLI0tsqkK9Y;F9WV%F=?4oYu^@&+u!pp?EI8CUz=eYNyd%fJ<e!L_d*dLIqu>8nA;4%8%>3u$7ve%8E*uDy!k<2c$Ut+jS(}WzZzk#pLdvNhjI^LbJE>lf>P4QS>3*4z*X(boLN>099oFMcU2m5;bAp0?nAzj<hg5mkQ%j4jV3q$yQ%UETox;$d=c02mU|@s=HYmMuw*@DLQM+f_d0j>TTWQQhEVfH2<YD3l`#c!}eWzut8X>Wqd#N-LXgORKA^3!=gqxR!a)=)b^JLU5nL+icm^F!Mplpp^Zz%{&4c}~tYnVXDMmY?BFqvDz(wNOf0T^IHmVs4oBq*vm1+-L*fCP}U;b@3&l<-hb@DR{Rn1^P@fkTnRhj^DBxhD(MO<Xa~v=Qz=oI!RwA(Z`?fHsP@mKsli1NmoIhslnf<e{6W(%BlPRp}QfpG;z#)o5=}f~-TgZw)Tr9ei<DOylq@=S4Btd9s8%Pm=dP2V#1sAl$tr>d}ZywEO^pM61pId2M{1HenVOT5uQ>LVTLbV=1pC<PeMK7SA-GFBlQ}#Mb8Qs1uvKq|=V;d*2N|-6RJ!akQkYJX>&p>vfT~#W0bW@nv~jBN?R+x_Ni_u8C)vu8p3HJllsNCrpWMyU9)OvyCkK%Bv&jP23-H@MLZH&ZcL=L0HXfq=X(5DjkvMR<kQzj8&mkjJvXG>K>7^{rI_&kr^xuhjPZ_3;6LVf+JOj?+eHu<2m7N%e{$0n>31rQZ@P_(wXhD?m-1gk_!RXE2*Rx(t_uMt-bYxeMmjaUC-bw47sZu_C|1)AI5Lb*~Voxnx1f0^FIII!*ws<ooCOrhDr_0U6G)}lW-G%0&*nB2y)1idG48g^Wm|a#HGAfmBX{Gl1NzhuDsWG`!!oOJe5PUlJ$6qYp4YtA`ApA)`{tPefY_Cu9(?prcltxDa_KX^nntV>O0!|^W+EVOP#bNui{^86q@V@le=1JSo4nf1I!{NLq{m+!HY!!VLNN%IrUTHrJVp2tV#o=&{JY>#)RNA>Kt@(Wpy$%+HR?DWG#bnHd?)UmtZ5iW`9iVDGzmt!bWMlBr-bLbT}kN=L|q=P}aa_!8;=qaHGhRHYIluMb~ptBW&2Uig2iLwF_*8bBlL4qm3-#F}NFu`T@bO7!xBn%mBEQF-#0hF@|X<(RQQK&?4Zy#LfDWT(bIBS~+jGm$H2WX($2jG@k1HlnR56u!|@h%QYexl+&l1RWf_IaQL<g+ex}L5$x84->p?so8?K=jl~Y8fm&)&C{yYLW5n?73zP(ag!jP*>pJk})`w=Gut<7VP_Y%L!x2{KzxwFk9}MnMJjL+FUDgI?nVW-DwYKyAg9Kf9c<q6(y^v7tTt5lg=m~WpRQLN`=k*0Dxi%lz<JDYUnY3YP*Elm875**CAt_{ieIoqzbZtlljXaw-c)@m4jXVZ;irub-q>?g?sqx;3xN@MJ6T}d@YqytkFCE})F!a)k*Z!er*$f*$Q$1TRtz<nm6yzc!N_pEim><)sYcMh^I<-D)UHe3yG^7G`zr(&e*&pyRH4!{lH7C<-j9Q&;m9?}%zgv)DYGjI)DL_xr21q#FCP>uV!y8-CszshgUjpY)ir_gHrSK&N<)$`CheNl(5R*c_1l>^=Bm3S(^{0!4e3=s0{N=(Ik)lOz`lUkN(0WkTTaef;-z2~NZ~q_)5Q!I5;j0%igKr<;&2XAoVVRlWnv)8Lz96lS;=Wr!+bnW^fssKKqlC23?@nad4UkT0I-s2`^3l~v2&12=Txn69;hl{si+65p=f*RKp|}X>%5_VP5JT@SJ=(lPF3UIW1j1{%Codk(aK>%;{UsN0gdYpt?=KXMnBv$9-d8C=b+7RQS+2hSaPFCjk^<w_qshg|`{$mU7%S*GbJ<WuZmm3lj3iPtcG6M{Q^xmQ_?7=JRrP{c6;SCajw2{m2`q|#jumNW0sZg+x3MQbWatw=6QC~S^*%@Z9_NidHT0Q*CkBB;(D(A?;C!sQbR}GsI%|rpt+_^b(Lc5lI*E~%<Aqqrl0mlZOsdLLk<?&{KhiTp{UomWme07_{uK6!1sG+404F#={x`rTNZg{-!oXEH&7%Z?6YPK!1PUW+HZX^&w+Hkq2V{<iX^s!~6%JY<dNr#iI*9&){>{CG>K8>5pVOplI~r9=g<?>7fg}-da*se1uq1iSTm(FOrM8+`Sy)(QS}JB%TC1#QtHlcoF`bmUUvL^s;At=iZ9r9w>*4$lssOO62|RK1Ns+vHsW4$*(G4my0U-XT;ESlNJuaX~JQuCd)US%;&WbF-s-f;1-2R-78lQUD&EFv)?F@`aA50}M5xAH*H!?MhEJ^Y8KWXvdUi?XG1?O~?(gFo7QSMKqNL-y3<Q<-*leqCA6@WwJ_GhTb6m$?fQpGrGpcID}Ob>5dDpSOPd6>d*plu1=7EGiK1tD$$Z~VC4`<eOo8|~Qs6D{3#dHbx@mvs||4h28|<Q)xfwa{qI#tRnS9G&9QjJs>F2?b$~RXu$T5<Pv4Bvfg|yQ84n2h>JjSmj9{a!+A-ku3ch5})9fiYAB}L!kxX|93OBPO8(U5FZ>{kn^S#dWeIb6VGv=(n!~2^e#9dqq5ls`N~2aFUg-k{1si)ujz$AwjuHq_3*(u?M`;V33&H?N>K$JJTnrmYQdMuUyKJyhsn9Vr-#s8H!m<zqCHz#&5a&NdcEMVc%8kh27Vd?Nt}QroT7G2NE{Z+rQ2NzWnNQ-)sB{UCUM?U$|yl5*rUY8fdaz_<~;oF>fj?_EbshbxUtThS#xFLp6Fm{1ufvk139qdNT>P~zj6D*@Y8Lb+u$je)%cS$F4GI6>DhyG;D!0_o+$pOBXY+qL}hP-b22i@8BU0&BJ45Ra`+wmRw~V>I6c6;D|qst4nTbt%E=xjEX$(tz}l?eOOY{}o*Y?nlnkCo;Bg_|pCW|&0ys>QBW_RRtWi5_+I6;EAf09UE)*Pv`Z8}nV^_{BH5Y<=@^M0&2HRIDAWt#~abk|`%_tDS;l?-#6lMqHuR?qv4X89XNy_{ZYrg3s5FLH_*eg@V|Mu0_{>R^)c>Rqx-#YpBsndV|qks5ExX`h|;Y@p}+fz+X9L7W%irebPg~H+Zhyfv1?e-hBMyHC1?I$rS7A7&s>a?YJHK^r89-Pq>hSe$@l_EA+0#-LYF4?}N+F7i2u&tOWs9-CgfWy<~VnA~^cl3osPe&OpdpXNQ*kzP)=`c(@KEWp6YF2CYGwtSVz03GL!?lf_cW)Ne9bWRavrHsr^56eFPJTsA2gU?+&Ksc*QGzHry!Wpe%ekDSu6J$>?rckHGj^;XM1ilqM)NN>XF4?7f;lDjV)uQV<7q;F0yY}Sr90Lnhe_=|`yh&mJn*>+|H70fL;&<~b9;FGuH;k84uA0g_--zW&DEwh)r>%0O(|609b%Rz5!#@6#xhZiW6G6_BV!Q$djh1JT@C@Hr{%Utm_<0lrILuy^Vv)xD<05(`Uj?3mF1kBkYd=-1#Q^Wb`JNjLYMzki8PmBxvD-T7_K4QAu-HS;w7Rjdjm4PjfRY7^3yd~bjOViA2lgYWx-2GPS;U=CDO9EiG3D?bBkHsH&hYyfO}_cfusZa!;%LCzRnN}?4IulZr%F$+)}eid1<oI^wItQSXNsykZ{`Cx~RZB`Y-=Tb|pgDpr^qklJc>_izVv&i=~Of>Y@YBbmw0z0aFj<xz?QF;r(Q%lQP)J;ADIgPIio9D(#U$17mhdo^5pdOVwtutUEGuF%%%NjIQ=#NxG8wk6P?2G+>kKv2JN=aQR#9X@yWSw?I;TcpoMJ4ge`BNhnqBZ(?-8xzR+TeqkHAIVue7(?l$nic&uJl3uJpx0SaIgTUA;h42BP$RpYReeJ{M``wM^06vk9O!%85MfPTe?z*LEqW-bknQpe-odsbf%8fOQ^t*iU^8rO+xbyYd674f|y>WcYZBGeOCE9G0zUlDZbVPX4$}ub84?FfRm$Mp(>i$GwV`EV<L2b8c!!Bvew_s?RM9^&&b?~I?S8RnfVNPaa1Asj%{UmN==u-<e|AJFSeUO7*jf`7L($bU%64a{0M%9Fu_;Y&{s>SWeaPZ~j7>f`=g8X$pSsVQJ%6KL*uPA>%CT_zy@&5*y=|hXIOfB=-I>?zlSfpm%fS0%R$gdv7(D(oSfVe5|=!XpZEBi`cGL=Q2P&?R2|0Tvkke{M`NzF*|<HXdYq9?9C`tyTS#8p$JoFXE0npHS&5O1LaWTM6<>=mdM-=`;898I{yQ?Y#~m$wng_}L`_ml4ly!Wy9Y@tq{m=*NjCmE)+sv6G>2QaiWtSf+~y%WVGTzm5DB0eQn!MejpZbf>9RKU$A~&sYH@xqZw+`}uW~a)Ctj2Ya}cS0lBioK_x-!L1XqsxVD)%<X9Cu2qHQGR7@ZQU`dvk2X|?uJJUp-ki&5i#VXM5@AJKvqn%5G;3L9eEs+rgqE}UX9BSK{eSFSyOS&0dF4?vAB~yV%xaR4l!MFuc#0c;{b_D3j2KR8J4Pe2>@SYiW|Q}iQPbEf|L20}bTYvWvj<HN{)}`xt#&%i^A&F+rRNKac_DqoU4K>#u3-)>vVBB#LQ`L&PO@h+72<~}tYT#QJau;rPi;?$Cc?_rCDKFayxW7Xwt}LhFEuAz7SCWjyi-$YlTV;)pca$?bnMtAUj-e3=uv3L#Tmqll^m8OVh2giB)KI-=Lu*of7w-Yiu$F}baxlya+(^;Qc-K0YS>5&r*&_+(La+lHQ8u=O=My0%sARvG1OPVC3K4^ZF=buuzK#r33uB(nLgLO_G{QE(PL2VY-3eit%tJQexl{r1hzbBoFXGOKcTP^lSk}<8yMkN%ROJIx_hXZA5W$=<kV!otY0K5JA27l)nvQCNmb83K;4Zedm#DN>LvTO@ZZlX4fAHFsi}=jV2<xVF7YftRd?C(#8Z<{DzWgJ_^=guTBaMVzRFfsE~$15p9rr@lBGMF2<GwW^Bwt(pik)6T+xE<;hOz!^)WQzlkGlhbawFsQG@hJbk$!uPV)%TZ4cS8Fdyof!GF@dTe##d4lc=}SjAJkC3W{PoQ+0Y<Z3A@dA-}@ZYGW*Ts0*KG*N)5;161T9mXSH6n|nOius&!Bq7(JC$Pe)TUDdg*pu@=7WAF|Q`7EE!mKsgvpv*S*kLai@<Ff6^huK93%+3m2S`ch^)bT<?2u~>kuoU>vWY3Ya+D%wtnxpq<NeW1r;Sw7feW0<aZ5t4d5e?|0#%mH25Ih(!RIMiY|cA@9fR8>>k38&dJ9)ucGG`~i%g1z4k<C!K=)K>z8Hk~*^`m3*K7l`hyPI9i6Nehbjq86zctAR3K>nb2~Rd!a4$F8!VO)0;y;zgA_h9i6=~9@u`Guy^J8n$K)g5~cX9%a!ah5*iE*ZAkpRhTo&ALv>0`V>fK*UFw@YSh-m(gOB_~_#>CFD``IC9005{JMhd)O|;19`vbn`cGM?j29_LfD{n%>XI`J0t~yWJGGMD*HlT=}`R!IxJDzt|ejn9VRSU&8EBz_BIk!R;$qakJUEig1CL`{1)X(l;o7Z<8R1u3Q=3e2^PAL?DKGB)_9~wm=Yv|6-;E_>D$`|88ACSV7w#lp+*x;!8LZT)Wp^f9uV+Pgnl#wKrZll^9Y=ClL=yWxJW2NfK08vu96R<}V-rnVhkb&*+@hSc&coMsKOSH2zk*v($MVlW7`X9)GO`Qf-T0N<kCj$SAtf0cr(KSUl7@mnq~s=O$;`aR2BQ3-EWZ-E7Qeo_>C=dgRCp@?t+Q*2Yq=co2(LYYXUn-I^^vT|Y8+uwI>9%@~ari;MNv(temR;AZ`HccrliQe&}&w&7)j;40z=SIzuWCZv`<XW}$S9=qDiH~94}O*&dB5}ry99f27fe#)Y*JGbx3l}r-@dMf^}HBA)b%1!(xhh7UQ$tCah#o@+>nP3VioCK7aTT9s)>uQj6($SJaQRE_=mdTk1*?AO-`0XWm7{!7I!w2j+3aA0@0GHW*Jxk779BY=F+-u{KQH3Wgv-7LFJJ;^);WK25$pwdV3ULvT4zg*za6IsFbD*Ku`l>_=SzmRtZFsHky7;uQ9)Eay8k(jR#Bv_|_KL!(63t9tjC5pUXoZZ9w=hu<wyyJ9%@`cl?yTmzaidjhE?GX|y-vMWQY9<+7mw|66`Gy6QaX9O(X0!$4xC7*s%Pu?<PDt#(%@mkjSIuie#hAl->UY{jGt*ksoZm@dBI*x?<3sJedW~(Q{(u#X7602y#8FS%NyITYpy7_kjur<6dp;L?6dSF=Ns@k>DFUd*TqJy(u1*ONr~jp#NOsjFGSpl%{b^p`(%&9V0%1qW-_Q^W~H;bC)JU=T|&pPsfW<{JniTfwLx#LS-X?aeXoDu%i;mrcoW)kXhSu1*A^}?0`q&Vn61pm=&e~sNwOENvsaRzluV8$1M0xtuu)&ma`T?PmupxoYYqmlKFqI4lfl0g$}zX39!$6wsZq<TIz!Vc?T7?VN~KaEkhktJoT<3U=?F<QDo;m5q!Gx!HZ=_XxIOsdE}x%~3m5DGNz*bqN1p}e$zY2*Xx+hY)Xz=P#u7;mlStwVG)D@x7hX6tsYIW{AcQzTkJPr|0^eRPoqRPJN)EM?MsWp`X-~%Hmq^Qa<l+jjmzXfH*WY|)>J-25aA(bRb3bG~(*Ts*b?KYsTq!ZNCXho8Zsd3_J&Q;{D(Kb(0aI(;t=C}Y;AX5HDxiEFH8wp29wODNUzV7%5%Y{GDiaT_xx|ER1G2CMNP3f7m8jjMupO#P$?@z+IH{_lAM98-)vg)ekeh_A(QTV^8Z*qTDru7g{FcmVs}9_R2hKs`%9{dTkV~?~k??7SylLj+mcyEWCpAl`LfL~S2VUys*tdLmv5i%Vd;9e*nkjah5Y_HV3oRKi9b=j3;r#@y1#68hV7<sUN23xphc$9Zyo3zW^tQ8LU%gM$`n`XH;BH84$HYB1ku%r}XU`9HW<Iu}MWKLJKN+%@^vHAAn>1cnYl{sz3oAtpPRlvF6bC|JBzoZTnYnhWzaL=@iv_$1nXJTOLDjj!++pM{Mmr84Gy5Z@3~`qBTgkljXY=SZ$}dJ}m!=~)P|+B0eTz*3!}SdW@{@{ZoLcBA21BfKCRjpjq-*6we3A?N2+o&rVL9gK(Y5n*w=qADMyZoWXMk9%HBwDbjW^n60eiF>U6`Ol(DsPwkUste-rc3c&U*1@O$>R12`#lqHv^lnTnv7O1*(Mgz|@c?;O-V;N~)`yO`d_q16Z2A>tt@Sy%2-|HI9e?{-=@kcQR00XXEv8LyeTYKd>X_*#Neu#o`3B_1S87-c>83HMNBQsj#FX^SM`<nGQ(Hp)p3TZ8#mqYPXw?h~{piYSaUjj}QNVBO)99q{Yc8=nT5I<=_DsT$Xv{ymBxQD^riM`Jsu84jO!;fKBLa&cvH@X^$KXE=X90fgD609irM2m$(Z?YR|!kpPOoq5#OZq*`Gf|<1+^xB^B(WiOjF0B8|_8%a&m`;c2L!qbtp<h!0j_I#5iBVQd<v^yo@=dS8WY3UJBM8P+hlURW})x1*d1mgoZeaYV-$*wGMl6y$={IdAM^CG74iUUx13MGB|E5~c{S4{gV*I%GD3Fz2@~>TGE`Lfy!Shn|f<M*H@7fbJs`J0)7d6jGQ=&((qLHX}?lR==a%9;PPY``Rv|4cxxrsbwg;6URU*oDz-073}f~<~;c}DZX2A&DVybs3b;syF2X#Ll=AF7Um4Y)IS1rU~y%&v8+ksU1F6(7EdQ&3p*is61XBTDHMjuEeZeTcuVUM+w81I361JU)&iNRissG^rjcN#%u=q4|F7OD-kJ7Z7`uz)eB^LGK6KCk%TfRbPspx4yygHpGkXwe$2;;5VqiQsVm(=*hxc7g8zLL-eELgLs=Nai)ot3K1ahI&$>i+-`}E?2;ip@k6JcTJ(<`jYA|4tFQy=XJ70<*y*Qb`w!Cai?X&a|N_9b^Lnj3Y%;>6Hr9R0zrr)`O984jlCca;TcbpbndtPQ7UOG1WC5WYA#Qa2hv`(K6JRcGq+jaG$F1G9$Llh%TUlvY2K7ITCPXo-73ME5vtPcq!L@+LF(I&7&{qYp>$x7%8;2`4h!w*-7vSPgI|J6c@>5J20OBbKK+EJ~=R=$ixBnjvq`y?G-oSGz4#2-1=Sl$K!)ca&aqg$A^`f)le!-t0-;-(1u&|0~B%OdWl@^2VE|r%tgSH7>}$eL0Hjrw?t(6_{eWj7^(8*6%jQ{wXJEABOL24ZhgY`2vlUBvyRuV+P*u$w!jIfD%qddzGfe(5QKHx2vK!Wg=+?H;e)5NdcJxr3Rjty}2NoI?Tkl(5d#%kdTgiUddPt^C@ab4%Wf9N`v4gqCjJ?R&^`(eP^$nSDRK4q;pG>10b#}=Kc5;=eyjwc1J=rh97OYSU=KD{s#}<kfIoe`Pk->?|=0%XVsiTPZ$1QEOyv_pNZC<lg4`pPav`T7cQ;6!oO^Sb9Y3#wpq*swisqNCcWIF#+sub$b}-%XF+@o@Dk2_eeaS&5GQIh(~yP&g3JkUeV;m2SeJep2!ZYXBxUhv?D?jb<ukBHc`oRfW<Ly-ugvk-(O$!5(SCKIe$+xkrFKcmW)I?J$q48kApE?@|BRn$%%bopf1$TR6(z$gC#I6eOpqt4n3y6EY-@U=k*Gjk&`s8H<zmAf_gpc1?kPB0H^0McZG6u4&6^Q*jKsf6tr|<A!n4@?K>sbO?O2)Vq8!AsX26@m)c4KJ&E;o~Xm#L$&bf?O7c9>PbT!B3R*O0i?uLqHF%#ovhc_SKP0-G}b?p*zwA^^4A&ioxGc+|u^q0W5OIUb9Jk|xmbPY>L$SxkDA)yPuv=B*NdGVX?x^;BZgWDUv{{G}b-X!GSH*qi@XM=s|pUILB8n0^~R!u$4?Jqzt&eR+8XZn<Z5>xJU&jMAfL_dZ*|35{mKU-N;p5a8BJ}&Tdv<T#YzeQym3zSqdl$oRuPsDCk5}Cdv$>v<My<9pD{}F=@7l3+JHHqk(wR$z1lCOaZ6GkyzwX~OXsl<JwOc%N(30G8;ptS;xUPV2l=#8wdlJl`Bl+P)B+Q012luo_{yGrz$H8N|>q$D|V_Gpc*X|r{Ahf*tQgTg)atu{1wK6^6xef)Ui9Gt-36W{UA-Q{!UHeY%9#GA+du5#?n6K}rF!YF<kjk)`tt{<w;&K&@;R5O8zgbCo%hPSBjPZscT#+;%?BEAHTO(H%K2saS?GZIoCe}v$5iV^%GKRe#;a*9OSAi2;6hOXi672<U9zPJbO(QGvkPPeIm^LMF9tM)4OHL%&?KQC9wq5<ptD%#g_GO%oJ48J2IM{Y1Zaj={lJM4mwBspB%6PclPiSm##D(J;)N7}e3t7+xZV{Hhw**VrZIcIyJbn>-UXQ`j~Rj}TR{V6!3g+QK2Y5?-eM%f8O<M+2IA_Q(2A8n{)-&`q*4V=_C?|{-_uE~WYS)p=B-wRUYqzIv<6>@AZS`F+Wx(7q3YvQHb=+X30@&z46vfP{QmVM|2`E1cqXCP3xsmjpcm-F4m>^KVDO%N-ja?T)&xdz^T&WRl2++Q}o%j{gF<js`l<Fny6n*>%mSi3a%cJ1MPQZ>H!YuKd^?=zTyl;_|w%(ejnC127wxgjIOk#3iB#z=X*!~W{Z@Y>p=&9wk*slLHeS6vzsS&!bSv5K++w?!ddv_VaC9EGLc87RM#=x)+0Ws~+|qiNr`Xudsbxwkv`oKg<<@~n$XreE+uFe%Y)i=C=UEitJIRan$ZRK9Xcq@}r~1gBnOR<V>b?PVQ1T|Fy*dxsi%z0=4!G3;>|WA@}xxW1r+YXd%rcHyj>_A-6wUQXJR*yQVVOqbCMwrtGp(b=;Iy^@U%>@OV7WDew?ga7T%N4c@W!9Wm5vdd`2<x<D}(t!-zi&}he;<3i?3j3^x`52Ga?18-B2V<wR5y0-k+wEoH>D}0^4%Anl1M%aGkJx8Y2C}VmDzLVaPX!`?TGQU?wrllXZ|bZYJwXy@)|?lh3%cj$lw7%gBKO>LG}$JF)5{kpj&SIYqPRv+`6{T}Hay%zhbEt}Bi82OE*;DpVk@wOld0rAiT|?uIh?Mz+{fwsettY3)2mMMJhwkPkqrBQ038<+407%RKeke4r|vlXM9y9Q$KPJm%wzATJy8b>7|b}2#EXp<Y=<~yjg(|Ui{u#69)H_$YfiY%-nX4weNUt9w%gXp5+cCK<cd}}9Agck$lN4H`?36oFZNT>XZfurotI!um`1FzJsw-5md3I~eYF?q!<z7tQ_^5Hw&vA3MT&I7uTYb#AmgLYJRI{YJcaONTxG=GxpHT)M)|p>ttVxHi=|}7*8?hP6KR8OZ#4HT?bXjxhAG2!iGl;i&4OIU<US)cNuldVxB`Eq(r+x*yKY5IxS_(Olc(_?@it8@#&<Y`3pjPA-4{=(^wRiWOmkvoi?KCpf%7c<VT=dQ9?2V1k5^1&78SC7(nR2I#;{MGQpu~L*MY4sMRA0~l<Y+0iAJG_k!~j9CMF35dVZ-}uT+zrW;5LeMf21UdyDEg`c4#AlqizMvB&4Ci;d=aXyNp$Q?E}=M|kMXRJ&1mjG9zOAv=AOuJj2SRXSE|GNx+dFSnbsE=#8?qt;Z+HCnUB&NP~{a52iVJs%y%a>Yas^tj!iSyv<bn^8X}rhYVaqH^l=k55dMR-)mzH_-8P<6>0IMo-Tim^fU(Y(P)X&DIap^YGhW)<4d$^FWk?+t$7B9(}bzWnZWsn#t#>?A%;o_Ar+HbR#1rpe*luDtl=5@Z1q9Td&Ve%u(5oZV0c4;3D%ke?!;MDh$8U0Qyi~Z(@2=z7v>h^70+HJY;s>{X=H>$%EnVzoYBNH;7G5{%zN;48C|kdc)fnikZQ;cOGqC%Zm2{Fq_=N`@`Qp*!kqk?BI{vj5j7-R&NQqB0IRdJ=|Dl6N_Q&p6j+3GjE+g1*CL%{AB-cml|Rv%A9<wac;5NiBG-;-4B&L*6!AI;kRMO9;Z@WT-VaXWT$biByD659)6Y{#}fznmmI$4)9);>Whho}zKt)k#%s(gmOa@Y2L|8jbx4oMRM@FDFb6U;&%b1$G*sa~=rpXi;Cv;mfhse8wAF{}cB6^_Cfp2MliFPZUn#+o&c1LUKXHf&BpRb|Zdx*SZQ$SeoPok~6ED0#wDJ@e)yv9fo&2SX7wSiV`l#)zku?VF?aQS3I(ZDclci4OtkJxMo2ozlMjL)fUd(o@%WtD9t3Hd9pXDVW_2j{W@kBls7xM5w{@Pw;LEP%Xs8htlBSG=7VD~tY@Vs&GD5K>wjecDzv&<opknfKL#(%Wgm~S1cV@U?6)@`Hai(67S_eiru6|xb-92$NnZfxdelM@qOp{N9>asPZaLQTU`rC00L>#Yi0O3c#|OB%0Ar|8$?jXpL{s5#91n@u{-k2jh~u}&>6hjWzvO+%f7ayRr_C9y2hAc)#WpJ8Xc15C+G)B?Au+HPgC`wMYi=K^Dy?dc51l=L!%f>LV?-@mo<?uFsa2jmS&urb;a^5O3u-G7jwbO9H4ZYbOxbcWox#ra^?Hpuw+@z$g5%Y%1r5VX$CZPKG0UqVDR${w(JlYj=VTpes&+IfFlWxT<xzo>J`9zUEL{~NU)O7EMExCOoENLE0;!G=1uIWQW&iCXDqyUVz+s>nEx77v9(bI;FJF{z954k;GiPaHllbFgN;f4SPL^Kk+{)|;b91TBzkRFVI;wrA~a<GS*@f5of{V}|XJrX<UjNRJncM8`yA$r0sl3c(l*$)QA;A_+bsDXf4xRswhJAT}Z)-c~W(HoLY_r|UIb$Hun%AwQ)bP5M9VdE9&F&TuFzZYv-$XYQT*Jonu5K5(5-<0C|v_zONgqC4W0<2&TC@!wtqdbf@=FBF$g`|0ZBu?C|)^DCn5$+Oclr^Cx6G-knSl>FJa3gbr?2{jCrX1%#NZ}wPYToluaS(Qt*ikvjy=Q)3*6jx)q>{sSO1q&Df5eWuwwsa;`Qrz$uTFzExOLOp*7Uw`fpI~U37<&a^E{yhd2$nz^qJ2e~MopQ6hj%&A#e>2Afhh^7QnRuX&`;5W!3q&IH1oqtfJzyh`ypK@0X=$zvks$A<IIRX%I=z46M-%$<d8la>yKWZsZ3VNNBg7G9Wkzt%tjNq>3+mlEL}Yt{$R1z>58F?L8QaZ9kA)unQ`A_GN>t6(?Q>Q<FuMjvebl;Z0ggh%v7rWtSqnl)h<p-lxlR$(H$cDOV<3M>6J^+wwDz<FgZJ2nK?bCr=Ltuojo%*743y%c-tQqTQzhzK-k+XHQ`rZQ+8)JYmFrHznQ5i^6l3eiTlF9Y6kw8q3Q<S5=5cC1acOQdxoDrCscp`4jL|@eb}qL;cst?n7pLqx_>W}^IYpvu@m-(t8f|Oul@*>coLx|gQBEZDn_nZUR1aZVyZC8)2hf-CTx~Py+R$9PgN(J5MG)0F@qhhOboD>DrYLy2(aT?ZF=o>SnY1Jm6@ChT#)!hI^u^^^{VBnAKz&vLwsAm(<@;B7QigYX1fM$XSj<j0SGlIH!dx9E8y!!o9hQIQhmlN6CGZl2}Uiutu7IY$t?z$65#0UZfJ<GeG;}?Uc--Bo=Upn`KKxD1S$QXcdyjf+_5;Q1^P;#Q0bT}wNAP2kr;xH6dS1#=ih7T;iNJBTqwW@`?_K1w8zhf|MQtK{N2+x2j8VaVMxfj_}1a@{#|K@_7J5x6k-+qjP4B{KQ-1+UHi>Fk%FD8UkxW4MZM7HUr4=>d?I^)9HQdGB7VGr+Zp4@TQ&QaSC-#j$z5`na+mVED7M0AaKCwsmUU=cGWhhl$w91WIixx2=ra89eP|JmboeEhkY08A01{axZHV`;BRrzR$=P&TBC@IJ)3Y<BsPis0$lY#jG-an%ax=Ss7j<v_+?Caf%PTZ_@!Orhm|I%PFYcO{ItvTVdB#TDuR0U5#+8-D-HG%1)45aLd0MOBo#tN(o#V97?>)awD5eg0^qNdPEsDo@70yIvO{XI=QD}jux#4>iIZrdRDdFuUYxi&d3iPr8j6cU_G|}?KtNhrZXy|8l)PEXV6hrH7)*Vy1RGn)9TtP3+1UCSvByF69W17xRoIh7O-*4=ujD8nZwgivu^Zjl3**b3ucM_{>ZzsauAq$1#{9>+fDZgS*3Tg%E7w1Ey_TEEzH^uhDcjPSz<FRm1!K)*Txn}({F$9P|U7nluj`APJrlptSco#v%kMT(h$h~;i!5ED34jzQR|7`Gww|Nk<UyIN#XlXDgxJul}ZvFAC?u`0c{8L>MBhD&kr_%P!86nG%{W>9c6G!fi7_VQ^1p@LL8P;FymXHqAy<VfdVWEYvE(!=qN)YVe<Sevm#WE1&7rb(}*(Ui5fRD6N>ZaaSCw1BDbXGS2I@dQ8S?-Jx72|02BCE3l%ido9Scwak+v{GV_6e0zOb)^Js|woJT&~0cQ?uqc$u$ZtbYV#J!i~9UHFYjJTr_$u7iAtk8DWc4vPD;z14FW!EfQ(~4#7naEYvyN<OcfBkkK|9%ydf;Q;laxEMjC@8Q1wxh;%asnsJbA%po-9b1)(f4SjF;`MxxBKK#qzzd4=_eMUwZ<k>m+^btJJ;iOws+}sfhjaml@Ep+hbVSeE6l$u_<Qb2K3y9dxOb4KEhxo$8m*Nsd}HH#5J*{;TQ(f!&-H0HWa%sYgOZYj&_nIh3-G+3R8+nJ|-U{5p08wl<}cZ00wX%iyez&J+HE1WcTFSO*vpaz)2tS??ybVdLL&A>S=yWO3ZZ>uNnJ1CS5=nCYKiKsxMIHO=bPVh6!Gk`Ovmuu6~ppmRZE@1);z%vz&axE|lAcvnA&Oh`I8k|c}M2rWo$eifumyzIibR+!Z`-K*hKTV=pB3^bzuUk#d;+qqwfOvR&aQ6;p?ZBwP9Gj05Z5dOkwDGrJ?Q3HmKHMAL|7`f+j)ge|FbToe`|!>f+<G+l@-xi*0kwYk9tjp8Rvz4W{p?q)ZV;*h*lx1xKSAmQJpT1sN$L?Wq?D`(`zwDc$Pg+Y1XE7vP8N$~mnX7A>R4acocB>Oy3KZK+iVppQvj{mKYV}6z!;Dy#g~a2_2l+=+_zQm)>@|mTooDydKAox+6}CNccr|U;+K+5H>YIjD1;D1@Q|sx#3)6*MB-<rG{7W#P*XJ7?loLa&E}Vzo0}-}mQ71GCuBe>EzMu-51$=oNIazZqu+~In~D@R(tQ0sht@|X=go~f!yCVTbMV{-WcjDpFJF?U^DB16p~gjwMvlbxl1$zuAQ>FRkq|Hkz+$9LSq^RsiEXHrjA4pr9v}sL`}#Z6lAXVLnXpxzkkg%oX7=~48*hHQHxkDkz8QY~^!3w&!IKxzvxO>p%I8XrF~g*=JbMs~?qN2cdM~#+f6-mJvgFP$Us+mpCPVKEOAGmr9FgbSsW$=N)X>ngW93t;x%U?H?uEi)-iC)M@k<D%d!Kw#_d9lJhb|TPSEf5I1Dw@R1>SKuY#FuZiVrM7pp%;tm(!@p4X45hO**!0J!mVCd)ET*a=g^gsVLKGBVbp}wSH}FqV9j}*C(#-UN!Iu2n2t<+1?=sMSM{KVxm?jxB6<m*V%AFN(z}L1O1a~-B8=ienP9#i9+u0IIxUnpx678Zb{R!WA3!-0STga%8F5~)4}Io5vPwv8zP>F=nLQjIV=J*<r8$w0f_!4#!oWH5E4w$=m*ZGV!1el0kVGty9NWVUJ?16maI83vIiLK*2$-e%ZoqHuMmi0)GEg@vB1pMn~in1+w6)6Mylea+(+(e0U3M1I-PJ?@gfGlf~JZIp%9u(7$P_$V+JkM1z!;s8r6PF(Kk6~AF7ES+{EL$|Cj>1-h3e4`t${ifs#p~F2^-FvQI!*26t-=p52Cfi1zvZU*mR<`pl<Dq>(Qc-Qwlkl4GS)z;wX>6g1<SWk%MB&7snEu$HGzO=+xF%)$v{TwGgK7fCCin7h4B+NS7z?X<m}wvkv*!w&M{h6C(!Xg@amJr3Tm(SfesL~z2NrCw*p6k+MAwT4%(@5Ib0m`pZq{5W#v1-*{%&=}cCrQ>_;@&@4_PV7r>OX!K*Bopo0$G({m{4&m!F3)_b+~OIfmM=s9xkX!hbs?WC765lfZS6MzMjWeewQ3a`E<p;x#S52WL!FPkwumYs>Hx7z>b>o>j77Ce=`>*yA+vPqhoWZZQ-!6%Y9Y7i=8DC_`%7q9p9rugHrs>$#Ht6lwAJx@m8PEgRwbCxE4X4~)}W!Q8Jy4>jr1x96my&qHduqMuJUHW4${#ZzBn8_Jp|}BobY)Fk#pjlP9^Y^1g~Y-TWSN(i-wC734lZ(lK^iynNz{Zd`mC!7(Ub`5f@MYPhndU=vkrjZ1i#8GIlCm-A$O|_YsJ>x1V)9=k{b;opy{9T5<5!&gbSY0`Olbe3V~s7xJsQ!eSAi^FnUEuvl3A1sB+{a3Z>jZNibBym)=W-e#jsI`RrD*ML&pVYdaUH`<efkRy7#wET0RGIE8LC7c~RtgI9O<68vI+DWZ?wRXerblhgO+VMpmZZz=^)q?T)?af+)!n=ti<WwgiViUzyRUuc{WP$gAz8b5p6@SrDV!%aelEs#8tK8**{%E9}d^h}@9D}3<j<&Z6L%#!p7S7!YO*3|uh?+|oSKErDBbbPy?!N;<9Rl<0JE8w<?0v~cC_5Gm74lX$fb>*6?j@k<)5lVE0oBIzzr-d&TBOC`wfgxKkAuS(@~)<e^ooPr($562b`gp%pYk_r7`3&z-iC7o(3Z9p>jF&h?MG&WEW~S&F3TTtR|?!M61k&f>kBe|8NAwi{pULh?GnC!_D9Ub30Hxnk^+XFLrKKaOM|=nz^2`>)LkM_Af_tpymh=>jr>yOXYH=jz{SJ}U%^bY=%oCO7Q>2Om=xEHk{6)}L8LB&37MR_fvbkdhyd3oD21aCP@}m-+rgC#T?d?|1%@~B7OS44qMxQyb8|D2sVe*EJ?Qk|;>}nzU~Zc+8eYq8X~(Tq=pJWM1IdAo9VvoIM-iW8am}M{cp_bTA<_l6W6dOt0H{Gv3NAobBYoJNj#C~GFS;ed0EM{GL>3i~9KJzf8lJbs0WK;Wr%AmIad*5PZ(-}6J)&?ff(%El>ha*k-kbXXjNk4_alpY|1VV?058wqk*S)x{B0DlA5U$y$tz%MvI0NLeo}(G;@HbC^PJrFj>4fnxa6IZ^%aQSv&~>NdY^6McNcf#%9cjD>1IuO39hG-n#<l08YHBD%J~PY6aqlg5%2nyYSj>^25TP1}s0e&5dsTBi6ZEeF42x|Hm#&!{y*ua~=`%JR9_75o>=S&hP{K~#cgcg++Unqv2@gfLQUidZq^WD>0)R97mz+tDsghS!rqe>sSBBLW>8QDbSjo`HYDDto;5lk@>Lm_T=QbPl9i`eR%Y`91Bd(oVJoX|lUd-oLRlC6zRf>*Is~&Oh(Z{9LI(lfOaRX~qo1+WEQm#Z6OLai}4)br>CPP>Z=&Y$ll|aj3yW2kD1k03?N*h(?nAKhYjiT-03%_BZAwdiUXqk)|tih*$0wx`!{9vlZ-`_$Bp=qPif6UDlI`^1YQ=T1x7J`FsMsfEs8x_ce5m-7ka}pCpV?I3%alvs*{Aje2j5A$?mHUb^=M0`5z+#3p1An{wpN15;)BULUDx5M3H&n85)LyN{B(gMEJ}N9!_D~#*!SddG`Rn25w`Fc$Av}>uAH_FBdyEOkb!6O}*h&83FF>v+RL9bw1Gwl>jljI7f}Mk#NZGIySqrwQR)WPz9Axvqo{(eL7yBquqE<!w&*{azCvgM3n$eF#<Q(ak3#*B<6N8%GQ>Y2(Kw)eQ52(+8+xFj<S3YnT3M+|I)ldpN-W?vM+n;bJj@Ar_$P8|O0gg2)a#Ia-an79l#mUW+75C)Dlb22wcR61M>z1{w7h4<wiz9c1d3k*paCKw7-Cy?Qk%gZV6CnT(;Fzo|EGh`<Nsy0L!}p08LGh84G{trbDCxA&hWL$j;0xVNuh!6&l+9k3*PN7!@YL#&Mkjd3aT-&?z)Ggdz);V<Zff&dr6%pkIy6Gt->xA+el0X!xu2AQ3_e6|K#24mnHfcNH>LGK)fC|st;qumDvQ2~tIL<UK2_^<n=R6u%Nq!&V)E_7QuOV^vAeArFyCy-kWX!4&})}VxUZlV4yoSUf-6R>C;&yXUF+^xs{e@Wm>OVZRK<_7hr~VdI5#L|2>@v<3#ru+++>sor5enLLL>2j0$@VvoP_QO?V{Kz9NAyNd*+trp<CiS;dQR~fxD7lEaWfnnub@;>s)i&e!b>bO^u%jYjT3kvc(QdEe-~{z&A){V_rv?Q$Dvcf6+y7$*)MU!lnROSr6FUCXhR=o-0B#A;3;1!fjGQPg)6R_CjH$xaz`!U0E$GFS*71{PNO*Sks_l_<P^$)JiN$qE=AYAbdqIw3=St@ypEy2BC9eKjn5wS>#kb=!|22Rw7CzuJLZlB*Vf-!n^SFFI3sDV@YBZeKfDxK#2e(Vaz!=wkQ#jW3qV^D9Uj+ymm$VOsP?w5lu2pJFII>sFe)A59P{W-5hD191M9<TQh0K7^F#aOpLBkc&BOPMC4H@Kb(?6rpON>AtB<p(C=U<<h!CqpodPQyJ!oJwGWq;x87)Wy68O5%a+LU9s%?AaBpzy5uc^27)%c@jOcRn+A%T~F=c2Crs5G2-3>14`XxeAt)SG>77_X3RCF+eV^^9dxmaomlqZ`&UKAGu!!+@aX)VLf2ouWI6oC{3pe(?*L92-r2DxEkPmk5s7h~H!#R@mkGpX9hh+V{pk#Z9mM{xhT#;Q{AL9Dp18!Jg|AJ3Xvw1)R?!T=|1Ls9`$ww8e@3dWV+jAu;62H?tNj+PUn=taWKNT9;zwfL{KoXP?KVr&wE6LWmcHm$6{@KFUjqaZxe0Ik5zsB<E(AgRn0F)5gC>y<Icfs+nU62_;}^P`OPgh{JIHeUF}`AIrxdA@erKIQR7JE2Soc&lrw{-_ZEeXh!*LSrB{y?S@&pQYFnQxFo?cap9~&<5PMXhvGGM`j{MDp4>`Y$PZeHkFZhhRONycqS|M?`Oi40{=)>A8M6*gf-x3pFn^MBEB!MZbo`{+orr~;N9@ga8|Fs`Hy{Lc;ot;8;4NJ_l}u4zAQL2kg<sM2<n!}TG}L@t2EI+cupC(o*uq__QVW1wWddEPYYusB!b1(wH#?*mCCi(dnm8Fj8AO~Scr1FMmBWL{7QbIAS4hiG{1E{QQ0z)w#0a2aK;?-Url?%ueThNLR%=S9^N`DMLwztptqupB$IexlGIjQDHEGXyyZ;WBaadXu8L;cce?-qvER_ec*G~Mvq>h|_f=+6b4((@MNYw(Ub<6S-R{)*ip*S$?H15e5)YRta=~?+H4`Ip1Go{ox~lbpuVdE`>Ek3`iKdN~lc*I|pGnv5ai1Ys9rM|ATt`S|kL%~`)Yy)2B1uNeaRZF&NzlAO^|(qz!$!svTQ8tYqqWD37%!`&x}p?tkJ`-z)@_)#1Enj(dh;cXrhX~oI7V({NE|YfdwAO*>&gd6AdDL(@F7Xbhln9QIKb4dEca0PY9EqMG)qh<?*VJZ0lOf6<J>DmsXX~#%2&f&5@1E3Q^t1A%wdvPNVTav3K2UeB$&EfSg;1yzd<V=3gL~$pd{{pd~^8X+r-#zi2h14VJPMpC8WN3NhUnM(@>8UN(+s_Gi?%4slDI`iLzV5VyzTY`1oLjiEY93N@_bofQJpA1sWcaJd8J04&4%gc{E*vs3ccm(12_ahKJ;cAQ-v29};_<fI+)1lB%w2IF4buGzix<xuZ=ubTtv)32mRNZQuXIcRRfn$8j=HkLYjv8H25IDJ3vK>fxT)P!#$7`?s7_i{c<6jNQKrhk|UUq|rUXG;KIq#%q??wXVfCQR2k^1Lju%(E'

import os,sys,json,math,re,copy,io,time,base64,zlib,types,uuid,zipfile,threading,traceback,statistics,hashlib
from pathlib import Path
from collections import Counter,defaultdict
from concurrent.futures import ThreadPoolExecutor
from ortools.sat.python import cp_model as cp
from openpyxl import load_workbook as _openpyxl_load_workbook,Workbook
from openpyxl.styles import Font,Alignment,PatternFill,Border,Side
from openpyxl.worksheet.pagebreak import Break
from openpyxl.worksheet.page import PageMargins
VERSION='4.0'
DAYS='월화수목금'
T=None
ENGINE_LOCK=threading.RLock()

def backend():
 global T
 if T is not None:return T
 T=types.ModuleType('mandu_timetable_core');T.__file__=str(Path(__file__).resolve());sys.modules[T.__name__]=T
 source=zlib.decompress(base64.b85decode(LEGACY_SOURCE)).decode()
 marker='    # === Objective: 전체 패널티 합 + 조정 가능성을 반영한 교사 공정성 ==='
 if marker not in source:raise RuntimeError('시간표 엔진 연결 지점을 확인할 수 없습니다.')
 source=source.replace(marker,'    apply_annual_objective(E,model,x,teachers,puzzle_by_teacher,teacher_slot_to_puzzles,slot_infos,teacher_fixed_busy,teacher_penalty_terms,add_global_penalty)\n\n'+marker,1)
 source=source.replace('        for vars_here in grade_slot_units.values():','        add_structure_links(model,move_y,move_plan,x,puzzles)\n        for vars_here in ([] if move_plan.get("structured") else grade_slot_units.values()):',1)
 # 육아시간은 4·5교시를 감면하는 사유가 아니라 가능한 교시의 차이다.
 source=source.replace('load4 - 2','load4 - opportunity_limit(E,t,W["pa"],puzzle_by_teacher,teacher_fixed_busy,slot_infos,teacher_slot_to_puzzles)').replace('load5 - 2','load5 - opportunity_limit(E,t,W["pb"],puzzle_by_teacher,teacher_fixed_busy,slot_infos,teacher_slot_to_puzzles)')
 source=source.replace('fixed_p4 - 2','fixed_p4 - opportunity_limit(E,t,W["pa"],puzzle_by_teacher,teacher_fixed_busy,slot_infos,teacher_slot_to_puzzles)').replace('fixed_p5 - 2','fixed_p5 - opportunity_limit(E,t,W["pb"],puzzle_by_teacher,teacher_fixed_busy,slot_infos,teacher_slot_to_puzzles)')
 # 표시용 표는 본반 참여와 이동수업 교실을 구분한다. 고정배치의 원본 코드는 유지한다.
 source=source.replace('move_label = f"{g}학년 {group_code} {division}분반" + (f"\\n{division_info[\'name\']}" if division_info.get("name") else "")','move_label = f"{g}-{division} " + str(division_info.get("name") or "")',1)
 source=source.replace("return f'{value}  {summary[0]}/{summary[1]}/{summary[2]}'","return value",1)
 source=source.replace('    teacher_order = result_teacher_order(puzzles)','    class_rows_data = format_move_class_rows(class_rows_data,slot_infos)\n    teacher_order = result_teacher_order(puzzles)',1)
 source=source.replace('            parts = str(text).split(" ", 1)','            if re.match(r"^\\d+-\\d+ \\[.*\\]\\n",str(text)):\n                display_items.append(str(text));continue\n            parts = str(text).split(" ", 1)',1)
 source=source.replace("self.result_type=combo(['학급','교사'])","self.result_type=combo(['학급','교사','이동배치','학점검증'])",1)
 source=source.replace('    def result_targets(self,*args):\n','    def result_targets(self,*args):\n        if self.result_type.currentText() in ("이동배치","학점검증"):return extra_result_targets(self)\n',1)
 source=source.replace('    def preview_result(self,*args):\n','    def preview_result(self,*args):\n        if self.result_type.currentText() in ("이동배치","학점검증"):return extra_result_preview(self)\n',1)
 source=source.replace('        self.result_grid.clearContents()\n        for c,(day,period)','        self.result_grid.clearContents()\n        self.result_grid.verticalHeader().setSectionResizeMode(QHeaderView.Fixed)\n        for row in range(periods):self.result_grid.setRowHeight(row,52)\n        for c,(day,period)',1)
 source=source.replace('Y코드: 기본 패널티 90%, 공정성 15%, 일반 교사 최악의 125% 초과분 추가 조정','육아시간: 가능한 교시 비율 보정 · 일괄 감면 없음')
 source=source.replace("and any(not self.accept_teacher(t) for t in E.split_table_teacher_names(value)):return","and not fixed_subject_value(self,value) and any(not self.accept_teacher(t) for t in E.split_table_teacher_names(value)):return",1)
 source=source.replace("                # 등록하지 않은 한글은 막지 않는다.","                if str(value).strip() and str(value) not in self.owner.block_labels() and not re.fullmatch('[A-Za-z]+',str(value)) and not fixed_subject_value(self.owner,value) and any(not self.owner.accept_teacher(t) for t in E.split_table_teacher_names(value)):return False\n                # 등록하지 않은 한글은 막지 않는다.",1)
 source=source.replace("menu.addAction('연강 묶기',self.owner.block_selection);menu.addAction('연강 풀기',self.owner.unblock_selection);",'',1)
 source=source.replace('이동수업·회의에는 영향이 없고','이동수업에도 적용하며 회의는 그대로이고').replace('지정한 범위의 일반수업에만 적용됩니다.','지정한 범위의 일반수업·이동수업에 적용됩니다.').replace('지정한 범위의 일반수업에만 그 교사를 배치하지 않습니다.','지정한 범위의 일반수업·이동수업에 그 교사를 배치하지 않습니다.')
 source=source.replace('이동수업 배치 추천은 학교 정보 ⑩과 편성 실행에 있습니다. 육아시간 교사 감면·교시 회피와 1학년 부담 분담은 바꿀 수 없습니다.','이동 차수와 일반수업은 함께 편성합니다. 육아시간은 가능한 교시 비율로 보정하며 일괄 감면하지 않습니다.')
 source=source.replace('solver_obj.parameters.linearization_level = 0','solver_obj.parameters.linearization_level = 0\n        solver_obj.parameters.cp_model_presolve = not bool(move_plan and move_plan.get("structured"))',1)
 source=source.replace('solver_obj.parameters.num_search_workers = SEARCH_WORKERS','solver_obj.parameters.num_search_workers = 1 if move_plan and move_plan.get("structured") else SEARCH_WORKERS',1)
 # 시수 파일의 세부 교과는 입력 표에 보존하고, 엔진 판정에서는 표준 교과명으로 통일한다.
 source=source.replace("    original_groups=list(subj['교과'])","    subj['교과']=[canonical_subject_department(v) for v in subj['교과']]\n    original_groups=list(subj['교과'])",1)
 source=source.replace("if mapped:subj.at[index,'교과']=mapped","if mapped:subj.at[index,'교과']=canonical_subject_department(mapped)",1)
 source=source.replace("if expected and str(d['original_groups'][list(subj.index).index(idx)]).strip()!=expected:","if expected and canonical_subject_department(d['original_groups'][list(subj.index).index(idx)])!=canonical_subject_department(expected):",1)
 source=source.replace("str(ws.cell(r,2).value or '').strip()!=expected","canonical_subject_department(ws.cell(r,2).value)!=canonical_subject_department(expected)",1)
 source=upgrade_policy_core(source)
 exec(compile(source,T.__file__+':engine','exec'),T.__dict__)
 T.canonical_subject_department=canonical_subject_department
 T.PROGRAM_NAME='만두 시간표만들기 4.0';T.PROGRAM_VERSION=VERSION
 T.CREDIT=f'{T.PROGRAM_NAME} · 제작자 {T.AUTHOR}'
 T.Y_BASE_PENALTY_PERCENT=100;T.Y_FAIRNESS_PERCENT=100;T.Y_CAP_EXCESS_WEIGHT=0
 T.apply_annual_objective=apply_annual_objective;T.opportunity_limit=opportunity_limit
 T.fixed_subject_value=fixed_subject_value
 T.format_move_class_rows=format_move_class_rows
 T.extra_result_targets=extra_result_targets;T.extra_result_preview=extra_result_preview
 T.add_structure_links=add_structure_links;T.original_move_structure=T.move_structure;T.move_structure=structured_move_plan
 T.new_check_pool=lambda:ThreadPoolExecutor(max_workers=1)
 original_analyze=T.services.analyze
 def serial_analyze(*args,**kwargs):
  with ENGINE_LOCK:return original_analyze(*args,**kwargs)
 T.services.analyze=serial_analyze
 T.engine_command=lambda:(sys.executable,[] if getattr(sys,'frozen',False) else [str(Path(__file__).resolve())])
 oldload=T.load_inputs
 def load_with_context(a,b,engine):
  d=oldload(a,b,engine);engine.ANNUAL_CONTEXT=read_json_sheet(d['wb'],'연간참고',{});engine.MOVE_DISPLAY_CONTEXT=movement_display_context(d['wb']);return d
 T.load_inputs=load_with_context;T.engine_main=upgraded_engine_main;T.make_share_copy=make_public_timetable_copy
 return T

def integer(value,label,lo=0,hi=10000):
 try:n=float(value)
 except (TypeError,ValueError):raise ValueError(label+': 정수를 입력하세요.')
 if not math.isfinite(n) or not n.is_integer() or not lo<=n<=hi:raise ValueError(f'{label}: {lo}~{hi} 정수가 필요합니다.')
 return int(n)

def uid():return uuid.uuid4().hex

def write_json(path,data):
 path=Path(path);path.parent.mkdir(parents=True,exist_ok=True);temp=path.with_suffix(path.suffix+'.tmp');temp.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8');os.replace(temp,path)

def write_json_sheet(book,name,data):
 if name in book:book.remove(book[name])
 ws=book.create_sheet(name);text=json.dumps(data,ensure_ascii=False);ws.append(['만두 JSON',1])
 for i in range(0,len(text),24000):ws.append([text[i:i+24000]])
 ws.sheet_state='veryHidden'

def read_json_sheet(book,name,default):
 if name not in book:return copy.deepcopy(default)
 try:return json.loads(''.join(str(r[0] or '') for r in list(book[name].values)[1:]))
 except (ValueError,IndexError):raise ValueError(name+' 자료를 읽지 못했습니다.')

def dept_name(bucket):
 if bucket.startswith('사회'):return '사회과'
 if bucket.startswith('과학'):return '과학과'
 return {'국어':'국어과','수학':'수학과','영어':'영어과','기술·가정':'기술가정과','진로전담교사':'진로진학상담','분배 필요':'분배 필요'}.get(bucket,bucket+'과' if not bucket.endswith('과') else bucket)

def dept_key(value):
 v=re.sub(r'[\s·ㆍ]','',str(value or ''))
 return v.removesuffix('과') if v not in ('과학','사회') else v

def roster_bucket(record):
 department=record.get('department','분배 필요');detail=record.get('detail','')
 if department in ('사회과','과학과'):return department[:-1]+('('+detail+')' if detail else '')
 return {'국어과':'국어','영어과':'영어','수학과':'수학','기술가정과':'기술·가정'}.get(department,department)

def teacher_extra_ids(records,extras=()):
 # 구버전이 이름으로 저장한 예외도 등록 교사의 안정적인 ID로 읽는다.
 ids={t['id'] for t in records};names=defaultdict(list)
 for t in records:
  if t.get('name'):names[t['name']].append(t['id'])
 result=[]
 for value in extras:
  ident=value if value in ids else names[value][0] if len(names.get(value,[]))==1 else value
  if ident not in result:result.append(ident)
 return result

def normalize_teacher_extras(term):
 term['extras']={key:teacher_extra_ids(term['roster'],values) for key,values in term.get('extras',{}).items()}

def teachers_for(subject,department,records,extras=()):
 if department=='분배 필요':return [t['name'] for t in records if t['name']]
 extras=set(teacher_extra_ids(records,extras))
 def match(t):
  if t['id'] in extras:return True
  b=t['bucket'];return b==department or dept_key(dept_name(b))==dept_key(department) or department in ('사회(공통)','사회과','사회') and b.startswith('사회') or department in ('과학(공통)','과학과','과학') and b.startswith('과학')
 return [t['name'] for t in records if t['name'] and match(t)]

def assert_registered(name,records):
 if name and name not in {t['name'] for t in records if t['name']}:raise ValueError(f'학교 정보에 없는 교사입니다: {name}\n2. 학교·교사에서 먼저 이름을 등록하세요.')

def fixed_subject_value(owner,value):
 E=backend();known={str(ws.cell(r,3).value) for ws in owner.subjects if [c.value for c in ws[1][:6]]==['학년','교과','과목','학점','반','이동수업'] for r in range(2,ws.max_row+1) if ws.cell(r,3).value};subject,teacher=E.parse_fixed_subject(str(value),known)
 if not subject:return False
 if teacher and teacher not in owner.roster_names():raise ValueError('학교 정보에 없는 교사입니다. 2. 학교·교사에서 먼저 이름을 등록하세요.')
 return True

def rename_everywhere(table,subjects,old,new):
 E=backend()
 if old and old!=new:
  E.rename_teacher(table,subjects,old,new)
  for ws in table:
   for row in ws:
    for cell in row:
     if isinstance(cell.value,str):cell.value=cell.value.replace('('+old+')','('+new+')')

def rename_term_references(term,table,subjects,old,new):
 if not old or old==new:return
 rename_everywhere(table,subjects,old,new)
 for wave in term['waves']:
  for section in wave['sections']:
   for part in section['teachers']:
    if part['teacher']==old:part['teacher']=new
 meta=read_json_sheet(table,'연간이동구조',{})
 if meta:
  for occurrence in meta['occurrences']:
   for section in occurrence['sections']:
    if section.get('teacher')==old:section['teacher']=new
    for part in section.get('teachers',[]):
     if part['teacher']==old:part['teacher']=new
  write_json_sheet(table,'연간이동구조',meta)
 if old in term.get('metrics',{}):term['metrics'][new]=term['metrics'].pop(old)
 if term.get('result') and Path(term['result']).is_file():
  wb=load_workbook(term['result'])
  for ws in wb:
   for row in ws:
    for cell in row:
     if isinstance(cell.value,str):cell.value=new if cell.value==old else cell.value.replace('('+old+')','('+new+')')
  
  try:
   out=Path(term['result']).with_name(Path(term['result']).stem+'_이름갱신_'+uid()[:8]+'.xlsx');backend().atomic_save(wb,out,False);term['result']=str(out)
  finally:wb.close()

def legacy_work_signature(term,table,subjects):
 data=dict(roster=term['roster'],waves=term['waves'],students=term['students'],periods=term['grade_periods'],books=[{ws.title:[list(row) for row in ws.values] for ws in wb if ws.title!='연간참고'} for wb in (table,subjects)])
 return hashlib.sha256(json.dumps(data,ensure_ascii=False,sort_keys=True,default=str).encode()).hexdigest()

def previous_work_signature(term,table,subjects):
 # 조회 과정에서 생긴 우측·하단의 빈 셀은 입력 변경이 아니다.
 def content(ws):
  rows=[]
  for row in ws.values:
   vals=list(row)
   while vals and vals[-1] is None:vals.pop()
   rows.append(vals)
  while rows and not rows[-1]:rows.pop()
  return rows
 data=dict(roster=term['roster'],waves=term['waves'],students=term['students'],periods=term['grade_periods'],books=[{ws.title:content(ws) for ws in wb if ws.title!='연간참고'} for wb in (table,subjects)])
 return hashlib.sha256(json.dumps(data,ensure_ascii=False,sort_keys=True,default=str).encode()).hexdigest()


def work_signature(term,table,subjects):
 def content(ws):
  rows=[]
  for row in ws.values:
   vals=list(row)
   while vals and vals[-1] is None:vals.pop()
   rows.append(vals)
  while rows and not rows[-1]:rows.pop()
  return rows
 data=dict(roster=term['roster'],waves=term['waves'],periods=term['grade_periods'],books=[{ws.title:content(ws) for ws in wb if ws.title not in ('연간참고','학생개별검증계획')} for wb in (table,subjects)])
 return stable_digest(data)


def term_periods(semester):
 result={str(g):dict(zip(DAYS,[7,6,6,7,7])) for g in (1,2,3)}
 result['3']['화' if semester==1 else '월']=7 if semester==1 else 6
 return result

def empty_term(semester,classes=None):
 E=backend();settings=copy.deepcopy(E.DEFAULT);settings.update(semester=semester,meetings=[],class_counts=classes or {'1':8,'2':8,'3':8},move_grades=[1,2,3],move_keep=False)
 settings['periods']={d:max(term_periods(semester)[str(g)][d] for g in (1,2,3)) for d in DAYS}
 table,subjects=E.new_books(settings)
 return dict(settings=settings,table=base64.b85encode(E.book_bytes(table)).decode(),subjects=base64.b85encode(E.book_bytes(subjects)).decode(),roster=[],courses=[],waves=[],students=[],extras={},result='',metrics={},grade_periods=term_periods(semester),student_mapping={},source='')

def new_annual():return dict(format='mandu-annual-timetable',version=VERSION,school='',year=2027,active=1,terms={str(s):empty_term(s) for s in (1,2)},sisu_source={},history_weight=1)

def decode_books(term):
 E=backend();return E.load_workbook(io.BytesIO(base64.b85decode(term['table']))),E.load_workbook(io.BytesIO(base64.b85decode(term['subjects'])))

def encode_books(term,table,subjects):
 E=backend();term['settings']=E.read_settings(table)[0];term['table']=base64.b85encode(E.book_bytes(table)).decode();term['subjects']=base64.b85encode(E.book_bytes(subjects)).decode()

def sisu_preview(path,scenario=None):
 raw=json.loads(Path(path).read_text(encoding='utf-8-sig'));return read_adjusted_sisu_data(raw,scenario)

def import_sisu(annual,preview,classes):
 E=backend();annual.update(school=preview['school'],year=preview['year'],sisu_source=copy.deepcopy(preview['raw']));annual['sisu_source']['active']=preview.get('staffing_source',{}).get('scenario_index',preview['raw'].get('active',-1));annual['staffing_source']=copy.deepcopy(preview.get('staffing_source',{}))
 for sem in (1,2):
  term=empty_term(sem,copy.deepcopy(classes));term['courses']=[copy.deepcopy(c) for c in preview['courses'] if c['semester']==sem]
  term['settings'].update(school_name=annual['school'],year=annual['year']);table,subjects=E.new_books(term['settings']);term['roster']=[dict(id=uid(),name='',bucket=b,link='',auto_link=True,childcare='없음',childcare_days='',target=19,note='') for b,n in preview['counts'][str(sem)].items() for i in range(n)]
  for c in term['courses']:
   if c['elective']:continue
   C=classes[str(c['grade'])];mode=c['mode'];n=math.ceil(C/2) if '올림' in mode else C//2 if '내림' in mode else C;classnums=list(range(C-n+1,C+1)) if '내림' in mode else list(range(1,n+1))
   sheet={'국어':'국어','영어':'영어','수학':'수학','사회':'사회','과학':'과학'}.get(c['bucket'].split('(')[0],'교양')
   for cls in classnums:subjects[sheet].append([c['grade'],c['bucket'],c['name'],c['hours'],cls,None]+[None]*8)
  for c in term['courses']:
   if not any(x['name']==c['name'] for x in term['settings']['custom_subjects']):term['settings']['custom_subjects'].append(dict(name=c['name'],group=dept_name(c['bucket']),note='시수 계산기'))
  E.write_settings(table,term['settings']);encode_books(term,table,subjects);annual['terms'][str(sem)]=term

def sync_roster(term,table,subjects):
 E=backend();names=[r['name'] for r in term['roster'] if r['name']]
 if len(names)!=len(set(names)):raise ValueError('학교 정보의 교사 이름이 중복됩니다.')
 rows=[]
 for t in term['roster']:
  if not t['name']:continue
  problem=E.teacher_name_problem(t['name'])
  if problem:raise ValueError(problem)
  rows.append(dict(name=t['name'],department=dept_name(t['bucket']),detail=t['bucket'][3:-1] if t['bucket'].startswith(('사회(','과학(')) else '',target=t.get('target',19),childcare=t.get('childcare','없음'),childcare_days=t.get('childcare_days',''),note=t.get('note','')))
 E.write_roster(subjects,rows)

def save_annual(path,annual):
 data=copy.deepcopy(annual);data['saved_at']=time.strftime('%Y-%m-%dT%H:%M:%S')
 for t in data['terms'].values():
  normalize_teacher_extras(t)
  if t.get('result') and Path(t['result']).is_file():t['result_bytes']=base64.b85encode(Path(t['result']).read_bytes()).decode()
 
 if Path(path).is_file():
  import shutil
  backup=Path(str(path)+'.bak');temporary=backup.with_name(backup.name+'.'+uid()+'.tmp');shutil.copy2(path,temporary);os.replace(temporary,backup)
 write_json(path,data)

def load_annual(path,cache):
 p=Path(path)
 if p.stat().st_size>150*1024*1024:raise ValueError('연간 작업 파일이 너무 큽니다(150MB 제한).')
 data=json.loads(p.read_text(encoding='utf-8-sig'))
 if data.get('format')!='mandu-annual-timetable':raise ValueError('연간 작업 파일(.manduy)을 선택하세요. 기존 .mandu는 가져오기를 사용하세요.')
 if set(data.get('terms',{}))!={'1','2'}:raise ValueError('저장파일에 두 학기 자료가 필요합니다.')
 integer(data.get('year'),'학년도',2000,2200);integer(data.get('active',1),'학기',1,2)
 payloads={}
 for sem,t in data['terms'].items():
  for key in ('settings','roster','courses','waves','students','extras','grade_periods','table','subjects'):
   if key not in t:raise ValueError(f'{sem}학기 필수 자료 누락: {key}')
  normalize_teacher_extras(t)
  for g in ('1','2','3'):
   integer(t['settings']['class_counts'][g],'학급 수',1,60)
   for day in DAYS:integer(t['grade_periods'][g][day],f'{sem}학기 {g}학년 {day}교시',1,12)
  a,b=decode_books(t)
  try:
   if 'Sheet1' not in a:raise ValueError('고정배치 원본 시트가 없습니다.')
   sync_roster(copy.deepcopy(t),a,b)
   old=t.get('result_signature')
   if old and old in (legacy_work_signature(t,a,b),previous_work_signature(t,a,b)):t['result_signature']=work_signature(t,a,b)
  finally:a.close();b.close()
  if t.get('result_bytes'):
   content=base64.b85decode(t['result_bytes']);w=load_workbook(io.BytesIO(content),read_only=True)
   try:
    if '고정배치' not in w:raise ValueError(f'{sem}학기 결과에 고정배치 시트가 없습니다.')
   finally:w.close()
   payloads[sem]=content
  elif t.get('result') and not Path(t['result']).is_absolute():t['result']=str(p.parent/t['result'])
 # 모든 학기의 검증을 통과한 뒤 작업별 경로에 결과를 설치한다.
 if payloads:
  root=Path(cache)/('연간결과_'+uid());root.mkdir(parents=True,exist_ok=True)
  for sem,content in payloads.items():
   dest=root/f'{sem}학기_결과.xlsx';dest.write_bytes(content);data['terms'][sem]['result']=str(dest)
 return data


def course_bucket(term,grade,name):
 matches=[c for c in term['courses'] if c['grade']==grade and c['name']==name]
 return matches[0]['bucket'] if matches else '교과 미지정'

def read_moveplan(path,semester,term):
 data=json.loads(Path(path).read_text(encoding='utf-8-sig'));sem=str(semester)
 if data.get('format')=='mandu-moveplan':
  if int(data.get('schema',0))!=1:raise ValueError('지원하는 이동수업 양식은 schema 1입니다.')
  if data.get('school') and term['settings'].get('school_name') and data['school']!=term['settings']['school_name']:raise ValueError('이동수업 파일의 학교 이름이 현재 학교와 다릅니다.')
  if data.get('year') and integer(data['year'],'학년도',2000,2200)!=int(term['settings']['year']):raise ValueError('이동수업 파일의 학년도가 현재 작업과 다릅니다.')
  part=data.get('terms',{}).get(sem)
  if part is None:raise ValueError(f'{semester}학기 이동수업 자료가 없습니다.')
  waves=copy.deepcopy(part.get('waves',[]));students=copy.deepcopy(part.get('students',[]))
 else:
  if 'moves' not in data or 'students' not in data:raise ValueError('이동수업 양식(.moveplan) 또는 기존 .mban 파일을 선택하세요.')
  blocks=data['moves'].get(sem,{}).get('blocks',[])
  if not blocks:raise ValueError(f'{semester}학기 이동수업 표가 없습니다.')
  grade=integer(data.get('settings',{}).get('target_grade',2),'학년',1,3);waves=[];students=[]
  for b in blocks:
   wid=f'{grade}:{b.get("mgroup","")}:{b["label"]}';participants=sorted({int(c) for e in b['rooms'] for c in e.get('allowed',[]) if 1<=int(c)<=term['settings']['class_counts'][str(grade)]})
   waves.append(dict(id=wid,grade=grade,label=b['label'],hours=integer(b.get('credits',1),'학점',1,5),participants=participants,sync=f'{grade}:{b.get("mgroup",b["label"])}:{b.get("time",b["label"])}',sections=[dict(id=f'{wid}:{e["room"]}',subject=e['subject'],bucket=course_bucket(term,grade,e['subject']),room=int(e['room']),fixed=e.get('fixed'),allowed=[int(c) for c in e.get('allowed',[]) if 1<=int(c)<=term['settings']['class_counts'][str(grade)]],teachers=[]) for e in b['rooms']],imported=True))
  for st in data['students']:
   assignments={}
   for b,w in zip(blocks,waves):
    room=data['moves'][sem].get('assign',{}).get(st['sid'],{}).get(b['label'])
    if room is not None:assignments[w['id']]=f'{w["id"]}:{room}'
   students.append(dict(id=st['sid'],name=st['name'],previous_id=str(st.get('old_id','')),promoted_id=str(st.get('new_id','')),grade=grade,home=st.get('new_class'),number=st.get('new_no'),selections=st.get('electives',{}),assignments=assignments))
  # 기존 .mban에서 본반으로 전환되어 이동 표에 빠진 선택도 개인 연결을 보존한다.
  in_blocks={sec['subject'] for w in waves for sec in w['sections']}
  missing={n for st in students for n in st['selections'].get(sem,[]) if n not in in_blocks}
  for name in sorted(missing):
   hours=data.get('subjects',{}).get(sem,{}).get(name,{}).get('credits')
   if not hours:raise ValueError(name+': 기존 저장파일에 본반 전환 과목의 학점이 없습니다.')
   for home in sorted({st['home'] for st in students if name in st['selections'].get(sem,[])}):
    cohort=[st for st in students if st['home']==home]
    if not all(name in st['selections'].get(sem,[]) for st in cohort):raise ValueError(name+': 이동 표에도 없고 본반 전원 수강도 아닙니다. 완전한 이동수업 표를 가져오세요.')
    wid=f'{grade}:본반:{home}:{name}';sid=wid+':분반';waves.append(dict(id=wid,grade=grade,label=f'{name} · 본반{home}',hours=integer(hours,'학점',1,5),participants=[int(home)],sync=wid,sections=[dict(id=sid,subject=name,bucket=course_bucket(term,grade,name),room=int(home),fixed=int(home),allowed=[int(home)],teachers=[])],imported=True))
    for st in cohort:st['assignments'][wid]=sid
 for w in waves:
  w.setdefault('sync',w['id']);w['imported']=True
  for sec in w['sections']:sec['teachers']=[];sec.setdefault('bucket',course_bucket(term,w['grade'],sec['subject']));sec.setdefault('allowed',w['participants']);sec.setdefault('fixed',None)
 validate_moves(dict(term,waves=waves,students=students,detached_fixed=[]),require_teachers=False)
 return waves,students

def wave_subject_issues(wave):
 by_subject=defaultdict(list)
 for sec in wave.get('sections',[]):
  name=str(sec.get('subject') or '').strip()
  if name:by_subject[name].append(str(sec.get('room','?'))+'실')
 return [f'{wave["grade"]}학년 {wave["label"]}: 같은 차수에 같은 과목을 중복 배치할 수 없습니다. {name} ({", ".join(rooms)}). 차수 분리로 서로 다른 행에 배치하세요.' for name,rooms in by_subject.items() if len(rooms)>1]

def compiled_wave_subject_issues(book):
 meta=read_json_sheet(book,'연간이동구조',{});seen=set();issues=[]
 for occurrence in meta.get('occurrences',[]):
  if occurrence['wave'] in seen:continue
  seen.add(occurrence['wave']);wave=dict(occurrence,label=meta.get('wave_labels',{}).get(occurrence['wave'],occurrence['code']))
  issues.extend(backend().issue('치명적','동일 차수 과목 중복',detail,'table','연간이동구조','','차수별 분반 과목을 확인하세요.') for detail in wave_subject_issues(wave))
 return issues

def validate_moves(term,require_teachers=True):
 ids=set();student_ids={s['id'] for s in term.get('students',[])};promoted=set();positions=set()
 if len(student_ids)!=len(term.get('students',[])):raise ValueError('학생 식별자가 중복됩니다.')
 sections={};waveindex={}
 for w in term['waves']:
  if w['id'] in ids:raise ValueError('이동 차수 ID가 중복됩니다.')
  if not isinstance(w.get('id'),str) or not w['id'] or not isinstance(w.get('sync'),str) or not w['sync']:raise ValueError('이동 차수 ID와 동시 편성 ID는 빈칸 없는 문자열이어야 합니다.')
  ids.add(w['id']);waveindex[w['id']]=w;g=integer(w['grade'],'학년',1,3);h=integer(w['hours'],'학점',1,5);C=term['settings']['class_counts'][str(g)];w['grade']=g;w['hours']=h;w['participants']=[integer(c,'참여 반',1,C) for c in w['participants']]
  if not w['participants'] or len(w['participants'])!=len(set(w['participants'])) or any(not 1<=int(c)<=C for c in w['participants']):raise ValueError(w['label']+': 참여 반을 확인하세요.')
  if not w['sections']:raise ValueError(w['label']+': 분반이 없습니다.')
  duplicates=wave_subject_issues(w)
  if duplicates:raise ValueError('\n'.join(duplicates))
  rooms=[]
  for sec in w['sections']:
   if sec['id'] in sections:raise ValueError('이동 분반 ID가 중복됩니다.')
   if not isinstance(sec.get('id'),str) or not sec['id']:raise ValueError('분반 ID는 빈칸 없는 문자열이어야 합니다.')
   sections[sec['id']]=(w,sec);sec['room']=integer(sec['room'],'교실 번호',1,60);rooms.append(sec['room']);sec['allowed']=[integer(c,'분반 허용 반',1,C) for c in sec.get('allowed',w['participants'])]
   if not sec['allowed'] or not set(sec['allowed'])<=set(w['participants']):raise ValueError('분반의 허용 반은 차수의 참여 반 안에서 지정하세요.')
   if not sec.get('subject'):raise ValueError(w['label']+': 분반 과목이 비었습니다.')
   if sec.get('fixed'):
    sec['fixed']=integer(sec['fixed'],'고정반',1,C)
    if sec['fixed'] not in w['participants'] or sec['fixed'] not in sec['allowed']:raise ValueError('고정반은 참여 반·허용 반 안에서 지정하세요.')
   if require_teachers:
    parts=[p for p in sec.get('teachers',[]) if p.get('teacher') or p.get('hours')]
    if sum(integer(p['hours'],'분반 담당 시수',1,h) for p in parts)!=h:raise ValueError(f'{g}학년 {w["label"]} {sec["subject"]}: 교사별 시수 합계가 {h}여야 합니다.')
    allowed=teachers_for(sec['subject'],sec['bucket'],term['roster'],term['extras'].get(sec['id'],[]))
    for p in parts:
     assert_registered(p['teacher'],term['roster'])
     if p['teacher'] not in allowed:raise ValueError(p['teacher']+': 해당 교과 교사가 아닙니다. 다른 교과 추가로 먼저 허용하세요.')
  if len(rooms)!=len(set(rooms)):raise ValueError(w['label']+': 같은 차수에 교실이 중복됩니다.')
 if require_teachers:
  conflicts=moving_teacher_conflicts(term)
  if conflicts:raise MoveTeacherConflict(conflicts)
 for st in term.get('students',[]):
  if not st.get('previous_id') or not st.get('promoted_id') or not st.get('home') or not st.get('number'):raise ValueError('학생 자료에는 진급 전·후 학번, 진급 반·번호가 필요합니다.')
  st['grade']=integer(st['grade'],'진급 학년',1,3);st['home']=integer(st['home'],'진급 반',1,term['settings']['class_counts'][str(st['grade'])]);st['number']=integer(st['number'],'진급 번호',1,99)
  if not str(st.get('name','')).strip():raise ValueError('학생 이름이 비어 있습니다.')
  if not re.fullmatch(r'\d{4,5}',str(st['promoted_id'])):raise ValueError('진급 학번은 4자리 또는 5자리 숫자여야 합니다.')
  position=(st['grade'],st['home'],st['number'])
  if str(st['promoted_id']) in promoted or position in positions:raise ValueError('진급 학번 또는 반·번호가 중복됩니다.')
  promoted.add(str(st['promoted_id']));positions.add(position)
  got=[];times=set()
  for wid,sid in st.get('assignments',{}).items():
   if wid not in waveindex:raise ValueError(st['name']+': 없는 차수에 학생이 배정되어 있습니다.')
   w=waveindex[wid]
   if sid not in sections or sections[sid][0]['id']!=wid:raise ValueError(st['name']+': 분반 연결이 맞지 않습니다.')
   sec=sections[sid][1]
   if int(st['grade'])!=w['grade'] or int(st['home']) not in w['participants'] or int(st['home']) not in sec.get('allowed',w['participants']):raise ValueError(st['name']+': 허용 반과 배정 분반이 맞지 않습니다.')
   if sec.get('fixed') and int(st['home'])!=int(sec['fixed']):raise ValueError(st['name']+': 고정반이 맞지 않습니다.')
   if not sec.get('fixed'):
    if w['sync'] in times:raise ValueError(st['name']+': 같은 시간에 두 강좌가 배정되어 있습니다.')
    times.add(w['sync'])
   got.append(sec['subject'])
  # 학교지정/본반 전환 선택은 별도일 수 있으므로 실제 이동 분반의 선택 포함 여부를 검사한다.
  chosen=st.get('selections',{}).get(str(term['settings']['semester']),[])
  if any(n not in chosen for n in got):raise ValueError(st['name']+': 선택하지 않은 이동 과목입니다.')
  common={c['name'] for c in term.get('courses',[]) if c['grade']==int(st['grade']) and not c['elective']}
  if not set(chosen)<=set(got)|common:raise ValueError(st['name']+': 선택 과목 중 이동 분반 연결 또는 공통 과목에 없는 과목이 있습니다.')
  for w in term['waves']:
   if w['grade']==int(st['grade']) and int(st['home']) in w['participants'] and w['id'] not in st.get('assignments',{}):
    # 같은 sync의 다른 분리 표에 배정된 경우는 허용한다.
    if not any(waveindex[k]['sync']==w['sync'] for k in st.get('assignments',{})):raise ValueError(st['name']+': 이동 차수 배정이 누락되었습니다.')
 return True

def validate_choice_reference(term,students=None):
 students=term.get('students',[]) if students is None else students
 refs=term.get('choice_reference',[])
 if not refs or not students:return
 index={(int(s['grade']),str(s['previous_id'])):s for s in students}
 for row in refs:
  st=index.get((int(row['grade']),str(row['previous_id'])))
  if st is None:raise ValueError('선택 엑셀의 진급 전 학번이 이동수업 편성표에 없습니다. 두 자료의 대상 학년·학생을 확인하세요.')
  if row['name']!=st['name']:raise ValueError('선택 엑셀과 이동수업 편성표의 학번·이름이 일치하지 않습니다.')
  sem=str(term['settings']['semester'])
  if set(row['selections'].get(sem,[]))!=set(st['selections'].get(sem,[])):raise ValueError('선택 엑셀과 이동수업 표의 선택 내역이 다릅니다. 과목명 연결과 최종 신청 자료를 확인하세요.')

def make_simple(term,source,section_specs,allow_split=False):
 """각 과목/차수 1분반. 초과 강좌는 본반 범위를 나눈 독립 차수로 편성한다."""
 waves=[];blocks=defaultdict(list);C_by=term['settings']['class_counts']
 for spec in section_specs:
  if int(spec['sections'])>0:blocks[spec['grade'],spec['block'],spec['hours']].append(spec)
 for (g,block,h),specs in blocks.items():
  totals=[b for b in source.get('blocks',[]) if int(b['grade'])==g and int(b['sem'])==term['settings']['semester'] and b['block']==block]
  k=integer(specs[0]['periods'],'선택 차수',1,10) if specs[0].get('periods') else integer(float(totals[0]['credits'])/h,'선택 차수',1,10) if totals else max(1,math.ceil(sum(s['sections'] for s in specs)/C_by[str(g)]))
  required=math.ceil(max(s['sections'] for s in specs)/k);parts=required if required>1 and allow_split else 1
  if required>1 and not allow_split:raise ValueError(f'{g}학년 {block}: {k}차수보다 분반이 많은 과목이 있습니다. 차수 분리를 선택하세요.')
  C=C_by[str(g)]
  if parts>C:raise ValueError('차수 분리 묶음 수가 본반 수보다 많습니다.')
  cohorts=[list(range(1+i*C//parts,1+(i+1)*C//parts)) for i in range(parts)]
  model=cp.CpModel();x={(i,p,t):model.NewBoolVar(f's{i}_{p}_{t}') for i in range(len(specs)) for p in range(parts) for t in range(k)}
  for i,s in enumerate(specs):model.Add(sum(x[i,p,t] for p in range(parts) for t in range(k))==s['sections'])
  cap=max(math.ceil(sum(s['sections'] for s in specs)/(parts*k)),max(map(len,cohorts)))
  loads=[]
  for p in range(parts):
   for t in range(k):
    n=sum(x[i,p,t] for i in range(len(specs)));model.Add(n>=1);model.Add(n<=cap);dv=model.NewIntVar(0,100,'d'+str(p)+'_'+str(t));model.AddAbsEquality(dv,len(cohorts[p])*k-n*k);loads.append(dv)
  model.Minimize(sum(loads));sv=cp.CpSolver();sv.parameters.max_time_in_seconds=10;sv.parameters.num_search_workers=1;sv.parameters.cp_model_presolve=False
  if sv.Solve(model) not in (cp.FEASIBLE,cp.OPTIMAL):raise ValueError(block+': 차수·분반 수 조합을 만들지 못했습니다.')
  for p in range(parts):
   for t in range(k):
    wid=uid();label=f'{block} {t+1}차'+(f' / {p+1}묶음' if parts>1 else '');sections=[]
    for i,s in enumerate(specs):
     if sv.Value(x[i,p,t]):sections.append(dict(id=uid(),subject=s['name'],bucket=s['bucket'],room=len(sections)+1,fixed=None,allowed=cohorts[p],teachers=[]))
    waves.append(dict(id=wid,grade=g,label=label,hours=h,participants=cohorts[p],sync=wid,sections=sections,imported=False))
 return waves

def section_specs(term,source):
 result=[];settings=source.get('settings',{})
 for c in term['courses']:
  if not c['elective']:continue
  divisor=settings.get('divisor',{}).get(f'{c["grade"]}-{c["semester"]}',30)
  n=integer(c['sections'],'분반 수',0,100) if c.get('sections') not in (None,'') else math.ceil(float(c.get('demand') or 0)/float(divisor))
  result.append(dict(grade=c['grade'],block=c['block'],name=c['name'],bucket=c['bucket'],hours=c['hours'],sections=n))
 for s in result:
  total=next((b.get('credits') for b in source.get('blocks',[]) if int(b['grade'])==s['grade'] and int(b['sem'])==term['settings']['semester'] and b['block']==s['block']),0);ratio=float(total or 0)/s['hours'];peers=[x for x in result if (x['grade'],x['block'],x['hours'])==(s['grade'],s['block'],s['hours'])]
  s['periods']=int(ratio) if ratio.is_integer() and ratio>0 else max(1,math.ceil(sum(x['sections'] for x in peers)/term['settings']['class_counts'][str(s['grade'])]))
 return sorted(result,key=lambda s:(s['grade'],s['block'],s['hours'],s['name']))

def code_letters(n):
 out=''
 while True:
  out=chr(65+n%24)+out;n=n//24-1
  if n<0:return out

def compile_moves(term,table,subjects):
 E=backend();validate_moves(term)
 old_positions=defaultdict(set);oldws=table['Sheet1'];oldcols={c.column:E.slot_key(c.value) for c in oldws[1] if E.slot_key(c.value)}
 for row in oldws.iter_rows(min_row=2):
  key=E.class_key(row[0].value)
  if key:
   for cell in row[1:]:
    if cell.column in oldcols and E.is_ascii_move_code(str(cell.value or '')):old_positions[key[0],str(cell.value)].add(oldcols[cell.column])
 # 일반수업·회의는 보존하고 현재 이동수업 행과 배치만 갱신한다.
 ws=subjects['이동수업'];meeting=[list(r) for r in ws.iter_rows(min_row=2,values_only=True) if len(r)>2 and E.is_meeting_code(str(r[2]))]
 ws.delete_rows(2,ws.max_row)
 for row in meeting:ws.append(row)
 if '이동수업_분반과목' in subjects:subjects.remove(subjects['이동수업_분반과목'])
 for row in table['Sheet1'].iter_rows(min_row=2):
  for cell in row[1:]:
   if E.is_ascii_move_code(str(cell.value or '')) and not E.is_meeting_code(str(cell.value or '')):cell.value=None
 occurrences=[];maxroom={str(g):0 for g in (1,2,3)}
 for wi,w in enumerate(term['waves']):
  by_hour={}
  for sec in w['sections']:
   seq=[p['teacher'] for p in sec['teachers'] for _ in range(int(p['hours']))];by_hour[sec['id']]=seq
   maxroom[str(w['grade'])]=max(maxroom[str(w['grade'])],int(sec['room']))
  for h in range(w['hours']):
   code=code_letters(wi)+code_letters(h);teachers={s['room']:by_hour[s['id']][h] for s in w['sections']};names={s['room']:s['subject'] for s in w['sections']}
   E.update_move(subjects,None,w['grade'],code,1,w['participants'],teachers,names)
   occurrences.append(dict(id=f'{w["id"]}:{h}',wave=w['id'],grade=w['grade'],code=code,participants=w['participants'],sync=f'{w["sync"]}:{h}',hour=h,sections=[dict(s,teacher=by_hour[s['id']][h]) for s in w['sections']]))
 settings=E.read_settings(table)[0];settings['virtual_counts']={g:max(0,maxroom[g]-settings['class_counts'][g]) for g in maxroom};E.resize_books(table,subjects,settings,allow_loss=True);E.write_settings(table,settings)
 write_json_sheet(table,'연간이동구조',dict(occurrences=occurrences,grade_periods=term['grade_periods']))
 ws=table['Sheet1'];rmap={E.class_key(row[0].value):row[0].row for row in ws.iter_rows(min_row=2) if E.class_key(row[0].value)};cols={E.slot_key(c.value):c.column for c in ws[1] if E.slot_key(c.value)}
 for o in occurrences:
  previous=old_positions[o['grade'],o['code']]
  if len(previous)==1:
   sl=next(iter(previous))
   if sl in cols and all(ws.cell(rmap[o['grade'],c],cols[sl]).value in (None,'') for c in o['participants']):
    for c in o['participants']:ws.cell(rmap[o['grade'],c],cols[sl],o['code'])
 return occurrences

def movement_placed(table,occurrences):
 E=backend();ws=table['Sheet1'];rows={E.class_key(row[0].value):row[0].row for row in ws.iter_rows(min_row=2) if E.class_key(row[0].value)}
 return all(len({c.column for home in o['participants'] for c in ws[rows[o['grade'],home]][1:] if c.value==o['code']})==1 and all(sum(c.value==o['code'] for c in ws[rows[o['grade'],home]][1:])==1 for home in o['participants']) for o in occurrences)

def choices_excel(path,semester,grade=None):
 """선택 자료만 읽는다. 메모·성적·관계 정보는 가져오지 않는다."""
 wb=load_workbook(path,data_only=True);ws=wb.active;rows=[]
 try:
  # 기존 학교 선택 통계 양식(1행 선택군, 2행 과목, 4행부터 학생).
  names={c:str(ws.cell(2,c).value).strip() for c in range(8,ws.max_column+1) if ws.cell(2,c).value};sem=None;cols={}
  for c in range(8,ws.max_column+1):
   if ws.cell(1,c).value:
    m=re.search('([12])\\s*학기',str(ws.cell(1,c).value));sem=int(m[1]) if m else None
   if c in names and sem==semester:cols[c]=names[c]
  if not cols:raise ValueError('선택 통계 양식에서 해당 학기 과목 열을 찾지 못했습니다. 이동수업 저장파일로도 학생 자료를 가져올 수 있습니다.')
  for r in range(4,ws.max_row+1):
   ident=ws.cell(r,2).value;name=ws.cell(r,3).value
   if not ident or not name:continue
   ident=str(int(ident)) if isinstance(ident,(int,float)) else str(ident).strip();selected=[n for c,n in cols.items() if ws.cell(r,c).value in (1,'1',True,'○','O','✓')]
   if selected:rows.append(dict(previous_id=ident,name=str(name),grade=grade,selections={str(semester):selected}))
  return rows
 finally:wb.close()


def available_slots(E,teacher,slot_infos,possible=None,busy=None):
 return [i for i in slot_infos if not E.childcare_blocked(teacher,i['slot_id']) and (possible is None or possible.get((teacher,i['slot_id'])) or busy and busy[teacher,i['slot_id']])]

def opportunity_limit(E,teacher,period,by_teacher,busy,slot_infos,possible=None):
 if teacher not in E.Y_MOVE_TEACHERS:return 2
 available=available_slots(E,teacher,slot_infos,possible,busy);load=len(by_teacher.get(teacher,[]))+sum(bool(busy[teacher,i['slot_id']]) for i in slot_infos)
 return max(2,math.ceil(load*sum(i['period']==period for i in available)/max(1,len(available))))

def apply_annual_objective(E,model,x,teachers,by_teacher,slot_to_puzzles,slots,busy,penalties,add):
 context=getattr(E,'ANNUAL_CONTEXT',{});history=context.get('history',{});weak=integer(context.get('weight',1),'학기간 반영 강도',0,3)
 previous_scores=[float(v.get('score',0)) for v in history.values() if v.get('hours',0)>0];median=statistics.median(previous_scores) if previous_scores else 0;E.EDGE_EXPECTED={}
 for ti,t in enumerate(teachers):
  available=available_slots(E,t,slots,slot_to_puzzles,busy);A=max(1,len(available));load=len(by_teacher.get(t,[]))+sum(bool(busy[t,i['slot_id']]) for i in slots);E.EDGE_EXPECTED[t]=dict(hours=load,available=A,expected={str(p):load*sum(i['period']==p for i in available)/A for p in (1,7,4,5)})
  counts={}
  for period in (1,7,4,5):
   where=[i['slot_id'] for i in slots if i['period']==period];avail=sum(i['period']==period for i in available)
   n=sum(int(bool(busy[t,s]))+sum(x[pid,s] for pid in slot_to_puzzles.get((t,s),[])) for s in where);counts[str(period)]=n
   if avail:
    d=model.NewIntVar(0,10000,f'edge_balance_{ti}_{period}');model.AddAbsEquality(d,A*n-load*avail);add(2*d,'교시별 기회 보정 균형')
  prior=history.get(t)
  if not weak or not prior:continue
  for period in (1,7,4,5):
   expected=prior.get('expected',{}).get(str(period),0);delta=prior.get('counts',{}).get(str(period),0)-expected
   strength=min(8,round(abs(delta)*2))*weak
   if strength:add(strength*counts[str(period)]*(1 if delta>0 else -1),'학기간 교시 경험 교대')
  fri=[i for i in slots if i['day']=='금'];last=max((i['period'] for i in fri),default=0)
  target=[i['slot_id'] for i in fri if i['period']==last]
  current=sum(int(bool(busy[t,s]))+sum(x[pid,s] for pid in slot_to_puzzles.get((t,s),[])) for s in target)
  add((12 if prior.get('friday_last') else -3)*weak*current,'학기간 금요일 마지막 교시 교대')
  # 전학기 과부담 교사의 이번 학기 기존 벌점을 최대 8% 더 민감하게 본다.
  if median and prior.get('score',0)>median and penalties.get(t):
   pct=min(8,round(4*(prior['score']/median-1)))*weak;v=model.NewIntVar(0,100000000,'annual_relief_'+str(ti));model.AddDivisionEquality(v,sum(penalties[t])*pct,100);add(v,'학기간 과부담 완화')

def add_structure_links(model,y,plan,x=None,puzzles=None):
 for ids in plan.get('linked_units',[]):
  for other in ids[1:]:
   allowed=set(plan['units'][ids[0]]['allowed'])|set(plan['units'][other]['allowed'])
   for s in allowed:model.Add(y.get((ids[0],s),0)==y.get((other,s),0))
 if not plan.get('structured'):return
 # 분리된 본반 묶음도 같은 학년의 같은 교실을 동시에 쓸 수 없다.
 rooms=defaultdict(list)
 for unit in plan['units']:
  for room in unit['rooms']:
   for slot in unit['allowed']:rooms[unit['grade'],room,slot].append(y[unit['id'],slot])
 normal=defaultdict(list);index={p['id']:p for p in puzzles or []}
 for (pid,slot),var in x.items():
  puzzle=index.get(pid)
  if puzzle:normal[puzzle['grade'],puzzle['class'],slot].append(var)
 for key,variables in rooms.items():model.Add(sum(variables)+sum(normal.get(key,[]))<=1)

def structured_move_plan(d,grades):
 E=backend();meta=read_json_sheet(d['wb'],'연간이동구조',{})
 if not meta:return E.original_move_structure(d,grades)
 occurrences=meta['occurrences'];slots=d['slots'];known={(o['grade'],o['code']) for o in occurrences};info={i['slot_id']:i for i in slots};cols={i['slot_id']:i['col'] for i in slots}
 busy=defaultdict(bool);details=defaultdict(list)
 for (t,s),items in E.TEACHER_FIXED_DETAILS.items():
  keep=[it for it in items if (it.get('grade'),str(it.get('code',''))) not in known]
  if keep:details[t,s]=keep;busy[t,s]=True
 def kind(g,c,s):
  text=str(d['rows'][d['classes'][g,c]][cols[s]] or '').strip()
  if not text:return 'empty',''
  if (g,text) in known:return 'code',text
  if not any(f['grade']==g and f['cls']==c and f['slot']==s for f in E.FIXED_SUBJECT_CELLS) and E.extract_table_teacher_names(text,set(E.TEACHER_ROSTER)):return 'empty',''
  return 'fixed',text
 locks=E.read_move_locks(d['wb']);units=[];by_slot={};sync=defaultdict(list);dayrules=defaultdict(list);issues=[]
 for o in occurrences:
  if o['grade'] not in grades:continue
  found=E.move_code_slots(d,o['grade'],o['code'],o['participants'])
  if len(found)!=1:raise ValueError(o['code']+': 차수가 배치표에 한 번씩 있어야 합니다. 이동수업 배치를 준비하세요.')
  s=next(iter(found));teachers={x['teacher'] for x in o['sections']};locked=(o['grade'],info[s]['day'],info[s]['period']) in locks
  def permitted(sl):
   at=info[sl]
   if at['period']>meta['grade_periods'][str(o['grade'])][at['day']]:return False
   if any(kind(o['grade'],c,sl)[0]=='fixed' for c in set(o['participants'])|{int(sec['room']) for sec in o['sections'] if (o['grade'],int(sec['room'])) in d['classes']}):return False
   if any(busy[t,sl] or E.childcare_blocked(t,sl) for t in teachers):return False
   if any((t,o['grade'],c,sl) in E.TABLE_CLASS_TEACHER_BLOCKS for t in teachers for c in o['participants']):return False
   return True
  allowed=([s] if permitted(s) else []) if locked else [i['slot_id'] for i in slots if permitted(i['slot_id'])]
  u=dict(id=len(units),grade=o['grade'],slot=s,day=info[s]['day'],period=info[s]['period'],cells={c:o['code'] for c in o['participants']},codes={o['code']},subjects=[],teachers=teachers,rooms={int(sec['room']) for sec in o['sections']},locked=locked,group=None,allowed=allowed)
  units.append(u);by_slot[o['grade'],s]=u;sync[o['sync']].append(u['id']);dayrules[o['wave']].append(u['id'])
  if not allowed:issues.append(E.issue('치명적','이동 차수 배치 불가',o['code']+': 학년 교시·육아·금지 시간 안에 놓을 자리가 없습니다.'))
 return dict(structured=True,grades=list(grades),units=units,by_slot=by_slot,groups=[],linked_units=[v for v in sync.values() if len(v)>1],day_rules=[v for v in dayrules.values() if len(v)>1],busy=busy,details=details,locked_slots=set(),issues=issues,fatal=bool(issues),kind=kind)

def seed_movements(term,table,subjects,seconds=20):
 E=backend();d=E.load_inputs(table,subjects,E);meta=read_json_sheet(table,'연간이동구조',{});occ=meta.get('occurrences',[])
 if not occ:return
 model=cp.CpModel();v={};classes=defaultdict(list);teachers=defaultdict(list);rooms=defaultdict(list);sync=defaultdict(list);days=defaultdict(list);ws=table['Sheet1'];rmap={E.class_key(row[0].value):row[0].row for row in ws.iter_rows(min_row=2)}
 for n,o in enumerate(occ):
  for i in d['slots']:
   sl=i['slot_id'];day,p=i['day'],i['period'];staff={sec['teacher'] for sec in o['sections']}
   if p>term['grade_periods'][str(o['grade'])][day] or any(d['blocked'][o['grade'],c,sl] for c in o['participants']) or any(E.childcare_blocked(t,sl) or d['busy'][t,sl] for t in staff):continue
   if any((t,o['grade'],c,sl) in E.TABLE_CLASS_TEACHER_BLOCKS for t in staff for c in o['participants']):continue
   v[n,sl]=model.NewBoolVar(f'seed{n}_{sl}')
   for c in o['participants']:classes[o['grade'],c,sl].append(v[n,sl])
   for t in staff:teachers[t,sl].append(v[n,sl])
   for section in o['sections']:rooms[o['grade'],int(section['room']),sl].append(v[n,sl])
   days[o['wave'],day].append(v[n,sl])
  model.Add(sum(x for (nn,sl),x in v.items() if nn==n)==1);sync[o['sync']].append(n)
 for vals in list(classes.values())+list(teachers.values())+list(rooms.values())+list(days.values()):model.Add(sum(vals)<=1)
 for ids in sync.values():
  for other in ids[1:]:
   for i in d['slots']:model.Add(v.get((other,i['slot_id']),0)==v.get((ids[0],i['slot_id']),0))
 sv=cp.CpSolver();sv.parameters.max_time_in_seconds=seconds;sv.parameters.num_search_workers=1;sv.parameters.cp_model_presolve=False
 st=sv.Solve(model)
 if st not in (cp.FEASIBLE,cp.OPTIMAL):raise ValueError('이동수업의 교사·차수·참여 반·금지 시간으로 시작 배치를 만들지 못했습니다. '+('조건 충돌입니다.' if st==cp.INFEASIBLE else '계산 시간을 늘려 보세요.'))
 for (n,sl),var in v.items():
  if sv.Value(var):
   for c in occ[n]['participants']:ws.cell(rmap[occ[n]['grade'],c],d['slots'][sl]['col']+1,occ[n]['code'])

def upgraded_engine_main(args):
 E=backend();out=Path(args.output or Path(args.table).parent);out.mkdir(parents=True,exist_ok=True);E.WORK_DIR=str(out);E.TABLE_FILE=args.table;E.T2_FILE=args.t2;E.STOP_FILE=args.stop_file;E.FAIRNESS_ANCHOR=None;E.INITIAL_ASSIGNMENT={}
 if getattr(args,'parent_pid',None):E.watch_parent(args.parent_pid);E.lower_engine_priority()
 E.SOLVER_RUN_MODE=args.run_mode;E.SOLVER_SHORT_TIME=args.short_time;E.SOLVER_SHORT_RUNS=args.short_runs;E.SOLVER_MAX_TIME=args.long_time;E.BATCH_RUN_COUNT=1;E.BATCH_RUN_INDEX=1;E.ASK_RELIEF_FILE=None;E.SEARCH_WORKERS=1
 d=E.load_inputs(args.table,args.t2,E);issues=E.fast_check(d)
 for i in issues:print(f'[{i["level"]}] {i["category"]}: {i["detail"]}',flush=True)
 fatal=[i for i in issues if i['level']=='치명적']
 if fatal:print('[입력오류] 사전점검 오류를 수정하세요.',flush=True);return 2
 puzzles,byclass,byteacher,candidates=E.build_input_puzzles(d);plan=E.build_move_plan(d,[1,2,3],puzzles,candidates)
 bounds=read_json_sheet(d['wb'],'연간이동구조',{}).get('grade_periods',{})
 if bounds:
  for p in puzzles:plan['candidates'][p['id']]=[sl for sl in plan['candidates'][p['id']] if d['slots'][sl]['period']<=bounds[str(p['grade'])][d['slots'][sl]['day']]]
 if any(not plan['candidates'][p['id']] for p in puzzles):print('[입력오류] 학년별 교시·고정·교사 금지 조건에서 일반수업을 놓을 자리가 없습니다.',flush=True);return 2
 if plan['fatal']:print('[입력오류] 이동 차수에 가능한 시간이 없습니다.',flush=True);return 2
 report=dict(summary=[],input_issues=issues,feasible=False)
 if args.check_only:
  print('[사전점검] 입력 구조·정원·시수 검사를 통과했습니다. 전체 해 존재 여부는 편성 실행에서 확인합니다.',flush=True);return 0
 if getattr(args,'start_from',None) and Path(args.start_from).is_file():
  hint,matched,missed=E.timetable_hint(args.start_from,d,puzzles,candidates);E.INITIAL_ASSIGNMENT=hint
 E.TEACHER_FIXED_DETAILS=plan['details'];E.FACILITY_FIXED=plan['facility_fixed']
 status,sv,x,penalty=E.build_and_solve_model(puzzles,byclass,byteacher,plan['candidates'],d['slots'],plan['busy'],move_plan=plan)
 if status not in (cp.FEASIBLE,cp.OPTIMAL):print('[편성실패] '+E.status_text(sv.StatusName(status)),flush=True);return 3
 placement={uid:s for (uid,s),var in penalty['move_y'].items() if sv.Value(var)};table=E.copy_book(d['wb']);E.apply_move_placement(table,d,plan,placement)
 rebuilt=E.load_inputs(table,args.t2,E);report['feasible']=True;path=E.write_result(rebuilt,status,sv,x,puzzles,report,penalty)
 if not path:return 4
 wb=load_workbook(path);ws=wb.create_sheet('교시_균형기준');ws.append(['교사','주당 시수','가능 시간 수','1교시 기준','7교시 기준','4교시 기준','5교시 기준'])
 for name,record in E.EDGE_EXPECTED.items():ws.append([name,record['hours'],record['available']]+[round(record['expected'][str(p)],3) for p in (1,7,4,5)])
 E.style_sheet(ws);wb.save(path);wb.close();print('[결과파일] '+str(path),flush=True);E.emit_progress(100,'이동수업·일반수업 통합 편성 완료');return 0

def result_metrics(path,roster,settings):
 E=backend();wb=load_workbook(path,data_only=True);names={t['name']:t for t in roster if t['name']};metrics={}
 # 반·교사 결과의 교사별 목록형 시트가 버전마다 달라도 전체 교사 표를 파싱한다.
 if '교사시간표' not in wb:wb.close();return metrics
 ws=wb['교사시간표'];headers=[str(c.value or '') for c in ws[1]];cols={i:E.slot_key(h) for i,h in enumerate(headers) if E.slot_key(h)}
 penalties={}
 if '교사패널티분석' in wb:
  rows=list(wb['교사패널티분석'].values);head=[str(x or '') for x in rows[0]]
  total=head.index('원래 교사 패널티') if '원래 교사 패널티' in head else next((i for i,h in enumerate(head) if '원점수' in h or '총점' in h),None)
  if total is not None:penalties={str(r[0]):float(r[total] or 0) for r in rows[1:] if r[0] in names and isinstance(r[total],(int,float))}
 for row in ws.iter_rows(min_row=2,values_only=True):
  name=str(row[0] or '')
  if name not in names:continue
  busy=[slot for col,slot in cols.items() if col<len(row) and row[col] not in (None,'','육아','회의')];count=Counter(p for d,p in busy);record=names[name];blockedfirst=record.get('childcare') in ('1교시만','1교시+마지막 교시');blockedlast=record.get('childcare') in ('마지막 교시만','1교시+마지막 교시');selecteddays=set(d for d in DAYS if d in record.get('childcare_days','')) or set(DAYS)
  available=[(d,p) for d in DAYS for p in range(1,settings['periods'][d]+1) if not (d in selecteddays and (blockedfirst and p==1 or blockedlast and p==(7 if settings.get('childcare_last')=='7교시' else settings['periods'][d])))]
  last=settings['periods']['금'];metrics[name]=dict(counts={str(p):count[p] for p in (1,7,4,5)},hours=len(busy),friday_last=('금',last) in busy,expected={str(p):len(busy)*sum(q==p for d,q in available)/max(1,len(available)) for p in (1,7,4,5)},score=penalties.get(name,0))
 if '교시_균형기준' in wb:
  for row in list(wb['교시_균형기준'].values)[1:]:
   if row[0] in metrics:metrics[row[0]]['expected']={str(p):float(row[i+3] or 0) for i,p in enumerate((1,7,4,5))}
 for name in names:
  if name not in metrics:metrics[name]=dict(counts={str(p):0 for p in (1,7,4,5)},hours=0,friday_last=False,expected={str(p):0 for p in (1,7,4,5)},score=0)
 wb.close();return metrics

def history_context(annual,semester):
 term=annual['terms'][str(semester)];history={}
 if semester==2:
  first=annual['terms']['1'];old={r['id']:r for r in first['roster']}
  for t in term['roster']:
   linked=old.get(t.get('link'))
   if linked and linked['name'] in first.get('metrics',{}):history[t['name']]=first['metrics'][linked['name']]
 return dict(weight=annual.get('history_weight',1),history=history)


def personal_schedules(term,result_path):
 E=backend();validate_moves(term);wb=load_workbook(result_path,data_only=True)
 if '고정배치' not in wb:wb.close();raise ValueError('현재 결과 파일에 고정배치 시트가 없습니다.')
 ws=wb['고정배치'];slots={c.column:E.slot_key(c.value) for c in ws[1] if E.slot_key(c.value)};homes={E.class_key(row[0].value):{slots[c.column]:str(c.value or '') for c in row[1:] if c.column in slots} for row in ws.iter_rows(min_row=2) if E.class_key(row[0].value)};wb.close()
 waves={w['id']:w for w in term['waves']};occ=read_json_sheet(decode_books(term)[0],'연간이동구조',{}).get('occurrences',[]);codeindex={(o['grade'],o['code']):o for o in occ};out={}
 for st in term['students']:
  if int(st['grade']) not in (2,3):continue
  schedule={};g=int(st['grade']);home=int(st['home'])
  if (g,home) not in homes:raise ValueError(st['name']+': 결과의 본반을 찾지 못했습니다.')
  for slot,text in homes[g,home].items():
   code=text.split('(')[0].strip();o=codeindex.get((g,code))
   if o:
    section=st['assignments'].get(o['wave'])
    if section is None:
     # 같은 시간의 다른 차수 분리 표는 이 학생의 대상이 아니다.
     raise ValueError(st['name']+': '+o['code']+' 차수에 개인 분반 연결이 없습니다.')
    sec=next((s for s in o['sections'] if s['id']==section),None)
    if sec is None:raise ValueError(st['name']+': 개인 분반 ID를 찾지 못했습니다.')
    schedule[slot]=dict(subject=sec['subject'],teacher=sec['teacher'],room=f'{g}학년 {sec["room"]}실',kind='이동')
   elif text and text not in ('수업없음','창체'):
    m=re.fullmatch(r'(.+)\(([^()]*)\)',text);schedule[slot]=dict(subject=m[1] if m else text,teacher=m[2] if m else '',room=f'{g}-{home}',kind='본반')
   elif text=='창체':schedule[slot]=dict(subject='창체',teacher='',room=f'{g}-{home}',kind='활동')
  out[st['id']]=schedule
 return out

def export_personal(term,result_path,folder,per_page=6):
 if per_page not in (6,8):raise ValueError('한 장에 6명 또는 8명을 선택하세요.')
 if not term.get('students'):raise ValueError('이동수업 편성 파일에 학생 정보가 없습니다. 개인 시간표는 학생·진급 학번·분반 배정이 있을 때 출력합니다.')
 schedules=personal_schedules(term,result_path);folder=Path(folder);folder.mkdir(parents=True,exist_ok=True);files=[]
 fill=PatternFill('solid',fgColor='DCE9F2');line=Side(style='thin',color='9EADB9');border=Border(left=line,right=line,top=line,bottom=line)
 for grade in (2,3):
  students=[s for s in term['students'] if int(s['grade'])==grade]
  if not students:continue
  wb=Workbook();wb.remove(wb.active)
  for home in sorted({int(s['home']) for s in students}):
   ws=wb.create_sheet(f'{grade}-{home}');members=sorted([s for s in students if int(s['home'])==home],key=lambda s:int(s['number']));periods=max(term['grade_periods'][str(grade)].values());cardrows=periods+3;cardsdown=per_page//2;pagerows=cardsdown*cardrows
   for n,st in enumerate(members):
    page,pos=divmod(n,per_page);r=page*pagerows+(pos//2)*cardrows+1;c=1+(pos%2)*7;size=7.5 if per_page==6 else 6.5
    ws.merge_cells(start_row=r,start_column=c,end_row=r,end_column=c+5);cell=ws.cell(r,c,f'{st["promoted_id"]}  {st["name"]} · {term["settings"]["semester"]}학기');cell.font=Font(name='맑은 고딕',size=9,bold=True);cell.fill=fill;cell.alignment=Alignment(horizontal='left',vertical='center');ws.row_dimensions[r].height=16
    for j,label in enumerate(['교시']+list(DAYS)):
     v=ws.cell(r+1,c+j,label);v.fill=fill;v.font=Font(name='맑은 고딕',size=size,bold=True);v.alignment=Alignment(horizontal='center',vertical='center');v.border=border
    ws.row_dimensions[r+1].height=13
    for p in range(1,periods+1):
     ws.row_dimensions[r+1+p].height=min(30 if per_page==6 else 25,(220 if per_page==6 else 164)/periods);ws.cell(r+1+p,c,p)
     for j,day in enumerate(DAYS,1):
      item=schedules[st['id']].get((day,p));text='' if item is None else item['subject']+('\n'+' · '.join(x for x in (item['teacher'],item['room']) if x) if item['teacher'] or item['room'] else '')
      ws.cell(r+1+p,c+j,text)
     for j in range(6):
      v=ws.cell(r+1+p,c+j);long=any(sum(1 if ord(ch)>255 else .5 for ch in line)>8 for line in str(v.value or '').splitlines());v.font=Font(name='맑은 고딕',size=(6 if per_page==6 else 5 if periods>=9 else 5.5) if long else size);v.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True);v.border=border
    ws.row_dimensions[r+periods+2].height=5
   from openpyxl.utils import get_column_letter
   for c in range(1,14):ws.column_dimensions[get_column_letter(c)].width=3.5 if c in (1,8) else 2 if c==7 else 9.8
   pages=math.ceil(len(members)/per_page)
   for page in range(1,pages):ws.row_breaks.append(Break(id=page*pagerows))
   ws.page_setup.paperSize=ws.PAPERSIZE_A4;ws.page_setup.orientation='portrait';ws.page_setup.fitToWidth=1;ws.page_setup.fitToHeight=0;ws.sheet_properties.pageSetUpPr.fitToPage=True;ws.page_margins=PageMargins(left=.2,right=.2,top=.2,bottom=.2,header=0,footer=0);ws.print_area=f'A1:M{pages*pagerows}';ws.sheet_view.showGridLines=False
  path=folder/f'{term["settings"]["school_name"] or "학교"}_{grade}학년_{term["settings"]["semester"]}학기_학생개인시간표.xlsx';wb.save(path);files.append(str(path))
 return files


from PySide6.QtCore import Qt,QTimer,QProcess,QSize
from PySide6.QtGui import QAction,QKeySequence,QFont
from PySide6.QtWidgets import (QApplication,QMainWindow,QWidget,QVBoxLayout,QHBoxLayout,QFormLayout,QGridLayout,QLabel,QPushButton,QLineEdit,QSpinBox,QComboBox,QListWidget,QStackedWidget,QTableWidget,QTableWidgetItem,QHeaderView,QAbstractItemView,QFileDialog,QMessageBox,QTabWidget,QDialog,QDialogButtonBox,QCheckBox,QInputDialog,QStyledItemDelegate,QCompleter,QGroupBox,QScrollArea)

STEPS=['1. 시작','2. 학교·교사','3. 교사·과목','4. 이동수업','5. 사전점검·편성','6. 수정·부분 재편성','7. 결과·저장']

def btn(text,fn):
 b=QPushButton(text);b.clicked.connect(fn);return b

def spin(lo,hi,value):
 s=QSpinBox();s.setRange(lo,hi);s.setValue(value);return s

def table(headers,widths):
 t=QTableWidget(0,len(headers));t.setHorizontalHeaderLabels(headers);t.setAlternatingRowColors(True);t.setWordWrap(False);t.verticalHeader().setDefaultSectionSize(34);t.horizontalHeader().setMinimumSectionSize(45)
 for i,w in enumerate(widths):t.setColumnWidth(i,w)
 t.setSelectionBehavior(QAbstractItemView.SelectRows);return t

def item(text,editable=True):
 v=QTableWidgetItem(str(text if text is not None else ''))
 if not editable:v.setFlags(v.flags()&~Qt.ItemIsEditable)
 return v

class TeacherPicker(QComboBox):
 def __init__(self,owner,key,subject,department,parent=None):
  super().__init__(parent);self.owner=owner;self.key=key;self.subject=subject;self.department=department;self.setEditable(True);self.setInsertPolicy(QComboBox.NoInsert);self.setMinimumWidth(115);self.refresh()
 def refresh(self):
  text=self.currentText();names=teachers_for(self.subject,self.department,self.owner.term['roster'],self.owner.term['extras'].get(self.key,[]));self.clear();self.addItems(['']+names+['＋ 다른 교과 교사 추가…']);self.setCurrentText(text)
  completer=QCompleter(names,self);completer.setCaseSensitivity(Qt.CaseInsensitive);completer.setFilterMode(Qt.MatchContains);self.setCompleter(completer)
 def allowed(self):return teachers_for(self.subject,self.department,self.owner.term['roster'],self.owner.term['extras'].get(self.key,[]))

class AllocationDelegate(QStyledItemDelegate):
 def __init__(self,owner,moving=False):super().__init__(owner);self.owner=owner;self.moving=moving
 def createEditor(self,parent,option,index):
  if (not self.moving and index.column() in (5,7,9,11)) or (self.moving and index.column() in (7,9,11,13)):
   key,subject,bucket=self.owner.allocation_context(index.row(),self.moving);box=TeacherPicker(self.owner,key,subject,bucket,parent)
   def activated(text):
    if text=='＋ 다른 교과 교사 추가…':
     self.owner.add_extra(key);box.refresh();box.setCurrentText('')
   box.textActivated.connect(activated);return box
  return super().createEditor(parent,option,index)
 def setEditorData(self,editor,index):
  if isinstance(editor,TeacherPicker):editor.setCurrentText(str(index.data(Qt.EditRole) or ''))
  else:super().setEditorData(editor,index)
 def setModelData(self,editor,model,index):
  if isinstance(editor,TeacherPicker):
   name=editor.currentText().strip()
   try:
    assert_registered(name,self.owner.term['roster'])
    if name and name not in editor.allowed():raise ValueError('해당 교과의 등록 교사만 입력할 수 있습니다. 다른 교과 추가에서 먼저 허용하세요.')
    model.setData(index,name)
   except ValueError as e:self.owner.error(e)
  else:super().setModelData(editor,model,index)

class UpgradeWindow(QMainWindow):
 def __init__(self,test_mode=False):
  super().__init__();self.test_mode=test_mode;self.loading=True;self.annual=new_annual();self.semester=1;self.path=None;self.preview_data=None;self.normal_refs=[];self.move_refs=[];self.changed=False;E=backend()
  self.legacy=E.App(test_mode=True);self.legacy.auto_timer.stop();self.legacy.menuBar().hide();self.legacy.nav.hide();self.legacy.school_title.hide();self.legacy.help_button.hide();self.legacy.save_button.hide();self.legacy.saved_label.hide();self.legacy.status.setWordWrap(True)
  original_edited=self.legacy.edited
  def edited():original_edited();self.mark()
  self.legacy.edited=edited
  for action in self.legacy.findChildren(QAction):
   if action.shortcut().toString() not in ('Ctrl+Z','Ctrl+Y','Ctrl+F'):action.setShortcut(QKeySequence())
  for b in self.legacy.findChildren(QPushButton):
   if b.text() in ('☰','연강 묶기','연강 풀기'):b.hide()
  self.legacy.accept_teacher=self.accept_teacher;self.legacy.guarded=self.guarded;self.legacy.error=self.error;self.legacy.show_recommendation=lambda p:None
  self.legacy.nav.currentRowChanged.connect(self.legacy_navigation);self.legacy.process_done=self.process_done
  self.legacy.ask_relief_box.setChecked(False);self.legacy.ask_relief_box.hide()
  self.legacy.recommend_button.hide();self.legacy.move_mode_note.hide()
  self.legacy.start_button.clicked.disconnect();self.legacy.start_button.clicked.connect(lambda:self.guarded(self.run_fresh));self.legacy.start_button.setText('전체 새 편성');self.legacy.start_button.setToolTip('일반수업 위치 고정을 모두 해제하고 새로 편성합니다. 현재 고정을 유지하려면 6. 수정·부분 재편성을 사용하세요.')
  for b in self.legacy.findChildren(QPushButton):
   if b.text()=='전체 사전점검':b.clicked.disconnect();b.clicked.connect(lambda:self.guarded(self.preflight))
  repeat=self.legacy.run_fields['full_repeat'];repeat.setValue(1);repeat.hide();self.legacy.advanced.layout().labelForField(repeat).hide()
  self.legacy.engine_error=lambda e:self.error(ValueError('편성 엔진을 실행하지 못했습니다: '+str(e)))
  root=QWidget();v=QVBoxLayout(root);v.setContentsMargins(12,10,12,10);self.setCentralWidget(root)
  bar=QHBoxLayout();self.heading=QLabel('만두 시간표만들기 4.0');self.heading.setStyleSheet('font-size:19px;font-weight:bold;color:#244a60');bar.addWidget(self.heading,1);bar.addWidget(QLabel('작업 학기'));self.term_box=QComboBox();self.term_box.addItems(['1학기','2학기']);bar.addWidget(self.term_box);bar.addWidget(btn('연간 파일 열기',self.open));bar.addWidget(btn('연간 저장',self.save));v.addLayout(bar)
  body=QHBoxLayout();self.nav=QListWidget();self.nav.addItems(STEPS);self.nav.setFixedWidth(195);self.nav.setSpacing(3)
  for i in range(self.nav.count()):self.nav.item(i).setSizeHint(QSize(185,43))
  body.addWidget(self.nav);self.stack=QStackedWidget();body.addWidget(self.stack,1);v.addLayout(body,1);self.pages=[]
  for _ in STEPS:
   page=QWidget();layout=QVBoxLayout(page);layout.setContentsMargins(8,4,4,4);layout.setSpacing(9);self.pages.append(layout);self.stack.addWidget(page)
  self.status=QLabel('1. 시작에서 시수 계산기 저장파일(.sisu)을 불러오세요.');self.status.setWordWrap(True);v.addWidget(self.status)
  self.build_start();self.build_school();self.build_normal();self.build_moving();self.build_solver_pages();self.build_result();self.term_box.currentIndexChanged.connect(self.switch_term);self.nav.currentRowChanged.connect(self.navigate)
  for text,shortcut,fn in [('저장','Ctrl+S',self.save),('열기','Ctrl+O',self.open)]:a=QAction(text,self);a.setShortcut(QKeySequence(shortcut));a.triggered.connect(fn);self.addAction(a)
  self.loading=False;self.restore_active();self.nav.setCurrentRow(0);self.resize(1380,900)
  screen=QApplication.primaryScreen()
  if screen:self.resize(min(1380,screen.availableGeometry().width()-24),min(900,screen.availableGeometry().height()-36))
 @property
 def term(self):return self.annual['terms'][str(self.semester)]
 def error(self,e):
  self.status.setText(str(e))
  if not self.test_mode:QMessageBox.warning(self,'확인 필요',str(e))
  else:print('UI_ERROR',str(e),flush=True)
 def guarded(self,fn):
  try:return fn()
  except Exception as e:self.error(e)
 def mark(self):
  if not self.loading:self.changed=True;self.setWindowTitle(('● ' if self.changed else '')+'만두 시간표만들기 4.0 · '+str(self.semester)+'학기')
 def accept_teacher(self,name):
  try:assert_registered(name,self.term['roster']);return True
  except ValueError as e:self.error(e);return False
 def build_start(self):
  v=self.pages[0];label=QLabel('시수 계산기의 학교·조정 후 교사 정원·개설 과목을 가져와 시간표 작성을 시작합니다.\n국어1·국어2처럼 교과별 임시 교사명을 만듭니다. 담당 수업은 표에서 배분합니다.');label.setWordWrap(True);v.addWidget(label)
  bar=QHBoxLayout();self.sisu_path=QLineEdit();self.sisu_path.setPlaceholderText('정원·시수 계산기 저장파일 (.sisu)');bar.addWidget(self.sisu_path,1);bar.addWidget(btn('파일 선택',self.choose_sisu));bar.addWidget(btn('내용 읽기',lambda:self.guarded(self.read_sisu)));v.addLayout(bar)
  form=QFormLayout();self.scenario=QComboBox();self.scenario.addItem('기준 정원',-1);self.scenario.currentIndexChanged.connect(lambda:self.guarded(self.read_sisu) if not self.loading and self.sisu_path.text() else None);form.addRow('정원 기준',self.scenario);self.import_school=QLabel('파일을 읽으면 학교 이름·학년별 학급 수·학기별 정원을 표시합니다.');self.import_school.setWordWrap(True);form.addRow(self.import_school)
  self.import_classes={str(g):spin(1,16,8) for g in (1,2,3)};row=QHBoxLayout()
  for g,s in self.import_classes.items():row.addWidget(QLabel(g+'학년 학급 수'));row.addWidget(s)
  form.addRow('학급 수 확인',row);v.addLayout(form);self.import_counts=table(['교과','1학기 교사 수','2학기 교사 수'],[240,180,180]);self.import_counts.horizontalHeader().setStretchLastSection(True);v.addWidget(self.import_counts,1)
  v.addWidget(btn('확인한 학급 수로 두 학기 입력 만들기',lambda:self.guarded(self.apply_sisu)));v.addWidget(btn('기존 시간표 .mandu 가져오기 → 현재 학기',self.import_native));self.start_note=QLabel('새 입력 만들기는 현재 연간 작업의 두 학기를 바꿉니다. 기존 작업은 먼저 연간 저장하세요.');self.start_note.setWordWrap(True);v.addWidget(self.start_note);v.addWidget(btn('제작: 만두파파 · 오픈소스 안내',lambda:self.legacy.show_licenses().exec()))
 def choose_sisu(self):
  p,_=QFileDialog.getOpenFileName(self,'시수 계산기 파일','','시수 계산기 (*.sisu)')
  if p:self.sisu_path.setText(p);self.guarded(self.read_sisu)
 def read_sisu(self):
  raw=json.loads(Path(self.sisu_path.text()).read_text(encoding='utf-8-sig'));selected=self.scenario.currentData();self.scenario.blockSignals(True);self.scenario.clear();self.scenario.addItem('기준 정원',-1)
  for i,s in enumerate(raw.get('scenarios',[])):self.scenario.addItem(s.get('name',f'조정안{i+1}'),i)
  self.scenario.setCurrentIndex(max(0,self.scenario.findData(selected)));self.scenario.blockSignals(False);self.preview_data=sisu_preview(self.sisu_path.text(),self.scenario.currentData());p=self.preview_data
  self.import_school.setText(f'{p["school"]} · {p["year"]}학년도 · 개설 과목 행 {len(p["courses"])}개\n1학기 {sum(p["counts"]["1"].values())}명 / 2학기 {sum(p["counts"]["2"].values())}명. 기간제는 파일의 합계 안에서 계산합니다.')
  for g,w in self.import_classes.items():w.setValue(p['classes'][g])
  self.import_counts.setRowCount(0)
  for b in sorted(set(p['counts']['1'])|set(p['counts']['2'])):
   r=self.import_counts.rowCount();self.import_counts.insertRow(r)
   for c,x in enumerate([b,p['counts']['1'].get(b,0),p['counts']['2'].get(b,0)]):self.import_counts.setItem(r,c,item(x,False))
 def apply_sisu(self):
  if self.preview_data is None:self.read_sisu()
  if self.changed and not self.test_mode and QMessageBox.question(self,'새 연간 입력','현재 두 학기를 새 입력으로 바꿉니다. 저장한 작업은 파일로 다시 열 수 있습니다. 계속할까요?')!=QMessageBox.Yes:return
  import_sisu(self.annual,self.preview_data,{g:s.value() for g,s in self.import_classes.items()});self.restore_active();self.mark();self.nav.setCurrentRow(1);self.status.setText('교과별 임시 교사명을 만들었습니다. 학교 정보에서 실제 이름으로 바꾸고 담당 수업을 배분하세요.')
 def build_school(self):
  v=self.pages[1];self.school_tabs=QTabWidget();v.addWidget(self.school_tabs,1);p=QWidget();pv=QVBoxLayout(p);self.school_tabs.addTab(p,'교사 명단·학기 연결');bar=QHBoxLayout();self.school_name=QLineEdit();self.year=spin(2000,2200,2027)
  bar.addWidget(QLabel('학교'));bar.addWidget(self.school_name,1);bar.addWidget(QLabel('학년도'));bar.addWidget(self.year);bar.addWidget(btn('학교 이름 적용',lambda:self.guarded(self.apply_identity)));pv.addLayout(bar)
  bar=QHBoxLayout();bar.addWidget(btn('교사 행 추가',self.add_teacher_row));bar.addWidget(btn('선택 교사 삭제',lambda:self.guarded(self.remove_teacher)));bar.addWidget(btn('이름 일괄 붙여넣기',lambda:self.guarded(self.paste_names)));bar.addWidget(btn('현재 명단을 다른 학기로 복사',lambda:self.guarded(self.copy_roster)));bar.addStretch();pv.addLayout(bar)
  self.roster_grid=table(['교과','교사 이름','권장 시수','육아시간','육아 요일','다른 학기 연결','비고'],[160,130,85,155,105,190,200]);self.roster_grid.setMinimumHeight(300);self.roster_grid.itemChanged.connect(self.roster_changed);pv.addWidget(self.roster_grid,1);self.roster_count=QLabel();pv.addWidget(self.roster_count)
  note=QLabel('같은 이름은 다른 학기의 등록 교사와 자동 연결합니다. 이름·계약이 바뀐 교사는 연결 칸에서 직접 선택할 수 있습니다. 연결 없음도 허용합니다. 이름 변경은 담당 과목·이동수업·고정/금지 칸과 저장된 결과에 반영합니다.');note.setWordWrap(True);pv.addWidget(note)
  p=QWidget();pv=QVBoxLayout(p);school_scroll=QScrollArea();school_scroll.setWidgetResizable(True);school_scroll.setWidget(p);self.school_tabs.addTab(school_scroll,'학급·교시·창체');form=QFormLayout();self.class_spins={str(g):spin(1,16,8) for g in (1,2,3)};self.activity_edits={str(g):QLineEdit() for g in (1,2,3)}
  for g in ('1','2','3'):row=QHBoxLayout();row.addWidget(self.class_spins[g]);row.addWidget(QLabel('창체 예: 월1,수5,수6'));row.addWidget(self.activity_edits[g],1);form.addRow(g+'학년 학급 수',row)
  self.period_grid=table(['학년']+list(DAYS),[100]+[100]*5);self.period_grid.setRowCount(3);self.period_grid.setMaximumHeight(160)
  for r in range(3):self.period_grid.setItem(r,0,item(r+1,False))
  self.lunch=spin(1,7,4);self.pe=spin(1,20,2);self.care_last=QComboBox();self.care_last.addItems(backend().CHILDCARE_LAST_OPTIONS);self.block_names=QLineEdit();self.history_weight=spin(0,3,1);form.addRow('점심 전 마지막 교시',self.lunch);form.addRow('체육 동시 수업 최대',self.pe);form.addRow('육아시간 마지막 교시 기준',self.care_last);form.addRow('수업 없는 칸 이름(쉼표)',self.block_names);form.addRow('학기간 부담 교대 강도(0=끄기)',self.history_weight);pv.addLayout(form);pv.addWidget(QLabel('학년별 마지막 교시'));pv.addWidget(self.period_grid);pv.addWidget(btn('학급·교시·창체 적용',lambda:self.guarded(self.apply_school)));pv.addWidget(btn('상세 편성 기준',lambda:self.legacy.guarded(self.legacy.edit_criteria)));pv.addWidget(btn('회의·협의 시간 설정',lambda:self.guarded(self.meeting_dialog)));pv.addWidget(btn('교과·특별실·대강 규칙',lambda:self.guarded(self.rules_dialog)));pv.addStretch()
 def apply_identity(self):
  self.annual['school']=self.school_name.text().strip();self.annual['year']=self.year.value()
  for term in self.annual['terms'].values():
   a,b=decode_books(term);s=backend().read_settings(a)[0];s.update(school_name=self.annual['school'],year=self.annual['year']);backend().write_settings(a,s);encode_books(term,a,b)
  self.legacy.settings.update(school_name=self.annual['school'],year=self.annual['year']);backend().write_settings(self.legacy.table,self.legacy.settings);self.mark();self.update_heading()
 def add_teacher_row(self):
  self.term['roster'].append(dict(id=uid(),name='',bucket='국어',link='',auto_link=True,childcare='없음',childcare_days='',target=19,note=''));self.fill_roster();self.mark()
 def remove_teacher(self):
  r=self.roster_grid.currentRow()
  if r<0:return
  t=self.term['roster'][r]
  if t['name']:
   if any(part['teacher']==t['name'] for wave in self.term['waves'] for section in wave['sections'] for part in section['teachers']):raise ValueError('이동수업 담당을 변경한 뒤 교사를 삭제하세요.')
   backend().delete_teacher(self.legacy.table,self.legacy.subjects,t['name'])
  for other in self.annual['terms'][str(3-self.semester)]['roster']:
   if other.get('link')==t['id']:other['link']='';other['auto_link']=False
  self.term['roster'].pop(r);sync_roster(self.term,self.legacy.table,self.legacy.subjects);self.fill_roster();self.mark()
 def fill_roster(self):
  self.loading=True;grid=self.roster_grid;grid.setRowCount(len(self.term['roster']));other=self.annual['terms'][str(3-self.semester)]['roster']
  for r,t in enumerate(self.term['roster']):
   for c,value in [(0,t['bucket']),(1,t['name']),(2,t.get('target',19)),(4,t.get('childcare_days','')),(6,t.get('note',''))]:grid.setItem(r,c,item(value))
   care=QComboBox();care.addItems(backend().CHILDCARE_TYPES);care.setCurrentText(t.get('childcare','없음'));care.currentTextChanged.connect(lambda value,r=r:self.care_changed(r,value));grid.setCellWidget(r,3,care)
   links=QComboBox();links.addItem('연결 없음','')
   for teacher in other:
    if teacher['name']:links.addItem(teacher['name']+' · '+teacher['bucket'],teacher['id'])
   links.setCurrentIndex(max(0,links.findData(t.get('link',''))));links.currentIndexChanged.connect(lambda _,r=r,w=links:self.link_changed(r,w.currentData()));grid.setCellWidget(r,5,links)
  self.roster_count.setText(f'{self.semester}학기 교사 {len(self.term["roster"])}명 · 이름 등록 {sum(bool(t["name"]) for t in self.term["roster"])}명');self.loading=False
 def care_changed(self,r,value):
  if self.loading:return
  self.term['roster'][r]['childcare']=value;sync_roster(self.term,self.legacy.table,self.legacy.subjects);self.mark()
 def link_changed(self,r,target):
  if self.loading:return
  t=self.term['roster'][r];other=self.annual['terms'][str(3-self.semester)]['roster'];old=t.get('link')
  if any(x['id']==target and x.get('link') and x['link']!=t['id'] for x in other):self.error(ValueError('이미 다른 교사와 연결되어 있습니다. 기존 연결을 먼저 해제하세요.'));self.fill_roster();return
  t['link']=target or '';t['auto_link']=False
  for x in other:
   if x.get('link')==t['id']:x['link']=''
   if x['id']==target:
    x['link']=t['id']
  self.mark()
 def roster_changed(self,cell):
  if self.loading:return
  r,c=cell.row(),cell.column();checkpoint=copy.deepcopy(self.annual);before_table=backend().copy_book(self.legacy.table);before_subjects=backend().copy_book(self.legacy.subjects);t=self.term['roster'][r];old=copy.deepcopy(t);fresh=bool(self.term.get('result_signature')) and self.term['result_signature']==work_signature(self.term,self.legacy.table,self.legacy.subjects)
  try:
   if c==0:t['bucket']=cell.text().strip() or '분배 필요'
   elif c==1:
    new=cell.text().strip();problem=backend().teacher_name_problem(new) if new else None
    if problem:raise ValueError(problem)
    if new and any(x['id']!=t['id'] and x['name']==new for x in self.term['roster']):raise ValueError('같은 학기의 교사 이름이 중복됩니다.')
    if old['name'] and not new:raise ValueError('기존 이름은 빈칸 대신 새 이름으로 변경하세요. 삭제는 선택 교사 삭제를 사용하세요.')
    other_term=self.annual['terms'][str(3-self.semester)];other=other_term['roster'];linked=next((x for x in other if x['id']==t.get('link') and x['name']==old['name'] and old['name']),None)
    if linked and any(x['id']!=linked['id'] and x['name']==new for x in other):raise ValueError('연결된 다른 학기에 같은 이름의 교사가 있습니다.')
    rename_term_references(self.term,self.legacy.table,self.legacy.subjects,old['name'],new);t['name']=new
    if linked:
     a,b=decode_books(other_term);other_fresh=bool(other_term.get('result_signature')) and other_term['result_signature']==work_signature(other_term,a,b);rename_term_references(other_term,a,b,old['name'],new);linked['name']=new;sync_roster(other_term,a,b);encode_books(other_term,a,b)
     if other_fresh:other_term['result_signature']=work_signature(other_term,a,b)
    same=next((x for x in other if x['name']==new and new and not x.get('link')),None)
    if t.get('auto_link',True) and not t.get('link') and same:t['link']=same['id'];same['link']=t['id']
    self.term['moves_dirty']=True
   elif c==2:t['target']=integer(cell.text(),'권장 시수',1,60)
   elif c==4:t['childcare_days']=cell.text().strip()
   elif c==6:t['note']=cell.text()
   sync_roster(self.term,self.legacy.table,self.legacy.subjects)
   if c==1:
    if fresh:self.term['result_signature']=work_signature(self.term,self.legacy.table,self.legacy.subjects)
    self.legacy.rebuild();self.legacy.edited()
    if self.term.get('result') and Path(self.term['result']).is_file():self.legacy.add_result(self.term['result'])
   self.mark();self.refresh_allocations();self.roster_count.setText(f'{self.semester}학기 교사 {len(self.term["roster"])}명 · 이름 등록 {sum(bool(x["name"]) for x in self.term["roster"])}명')
  except Exception as e:
   self.annual=checkpoint;self.legacy.table,self.legacy.subjects=before_table,before_subjects;self.error(e);self.refresh_allocations();self.fill_roster()
 def paste_names(self):
  names=[x.strip() for x in QApplication.clipboard().text().splitlines() if x.strip()];start=max(0,self.roster_grid.currentRow())
  if start+len(names)>len(self.term['roster']):raise ValueError('교사 행 수보다 이름이 많습니다. 학교 정보에서 교사 행을 먼저 추가하세요.')
  if len(names)!=len(set(names)):raise ValueError('붙여넣을 이름이 중복됩니다.')
  for i,name in enumerate(names):
   p=backend().teacher_name_problem(name)
   if p:raise ValueError(p)
  for i,name in enumerate(names):self.roster_grid.item(start+i,1).setText(name)
  self.fill_roster()
 def copy_roster(self):
  self.stash();other=self.annual['terms'][str(3-self.semester)]
  if any(x['name'] for x in other['roster']) and not self.test_mode and QMessageBox.question(self,'명단 복사','다른 학기의 교사 명단을 현재 명단으로 바꿉니다. 다른 학기 수업 담당은 직접 확인해야 합니다. 계속할까요?')!=QMessageBox.Yes:return
  copied=[]
  for t in self.term['roster']:
   x=copy.deepcopy(t);x['id']=uid();x['link']=t['id'];t['link']=x['id'];copied.append(x)
  other['roster']=copied;a,b=decode_books(other);sync_roster(other,a,b);encode_books(other,a,b);self.fill_roster();self.mark()
 def apply_school(self):
  old=copy.deepcopy(self.annual);a,b,settings=self.legacy.table,self.legacy.subjects,self.legacy.settings
  try:
   E=backend();s=copy.deepcopy(self.legacy.settings);s['class_counts']={g:x.value() for g,x in self.class_spins.items()};s['activities']={g:[x.strip() for x in self.activity_edits[g].text().split(',') if x.strip()] for g in ('1','2','3')};periods={str(g):{d:integer(self.period_grid.item(g-1,j+1).text(),'교시',1,9) for j,d in enumerate(DAYS)} for g in (1,2,3)};s['periods']={d:max(periods[g][d] for g in periods) for d in DAYS};s['lunch_after']=self.lunch.value();s['pe_max']=self.pe.value();s['childcare_last']=self.care_last.currentText();s['block_labels']=[n.strip() for n in self.block_names.text().split(',') if n.strip()];self.annual['history_weight']=self.history_weight.value()
   for rule in s['subject_rules']:
    if rule.get('name')=='체육관':rule['max']=self.pe.value()
   a,b=E.copy_book(self.legacy.table),E.copy_book(self.legacy.subjects);E.resize_books(a,b,s);self.legacy.table,self.legacy.subjects,self.legacy.settings=a,b,s;self.term['grade_periods']=periods;self.apply_grade_limits();self.legacy.rebuild();self.mark();self.status.setText('학급·교시·창체를 적용했습니다.')

  except Exception:
   self.annual=old;self.legacy.table,self.legacy.subjects,self.legacy.settings=a,b,settings
   raise
 def apply_grade_limits(self):
  E=backend();ws=self.legacy.table['Sheet1'];cols={c.column:E.slot_key(c.value) for c in ws[1] if E.slot_key(c.value)}
  self.legacy.settings['block_labels']=list(set(self.legacy.settings.get('block_labels',[]))|{'수업없음'})
  for row in ws.iter_rows(min_row=2):
   k=E.class_key(row[0].value)
   if not k:continue
   for c,(d,p) in cols.items():
    cell=ws.cell(row[0].row,c)
    if p>self.term['grade_periods'][str(k[0])][d]:
     if cell.value not in (None,'','수업없음'):raise ValueError(f'{k[0]}-{k[1]} {d}{p}: 교시를 줄이기 전에 배치를 지우세요.')
     cell.value='수업없음'
    elif cell.value=='수업없음':cell.value=None
  E.write_settings(self.legacy.table,self.legacy.settings)
  meta=read_json_sheet(self.legacy.table,'연간이동구조',{})
  if meta:meta['grade_periods']=copy.deepcopy(self.term['grade_periods']);write_json_sheet(self.legacy.table,'연간이동구조',meta)
 def meeting_dialog(self):
  E=backend();dialog=QDialog(self);dialog.setWindowTitle('회의·협의 설정');v=QVBoxLayout(dialog);label=QLabel('예: 교과협의 / 목:2 / 홍길동,김교사\n학교에 등록된 교사만 입력합니다.');v.addWidget(label);grid=table(['회의 이름','요일:교시','교사 이름(쉼표)'],[180,150,360]);v.addWidget(grid)
  existing={}
  for entry in self.legacy.settings.get('meetings',[]):
   code=entry['code'];m=existing.setdefault(code,dict(code=code,name=entry['name'],slots=[],teachers=[]));m['slots'].append((entry['day'],entry['period']))
  for row in self.legacy.subjects['이동수업'].iter_rows(min_row=2,values_only=True):
   if len(row)>2 and row[2] in existing:existing[row[2]]['teachers']=[str(name) for name in row[4:] if name]
  for m in existing.values():
   r=grid.rowCount();grid.insertRow(r)
   for c,x in enumerate([m.get('name','회의'),','.join(f'{d}:{p}' for d,p in m.get('slots',[])),','.join(m.get('teachers',[]))]):grid.setItem(r,c,item(x))
   grid.item(r,0).setData(Qt.UserRole,m['code'])
  def add():r=grid.rowCount();grid.insertRow(r);[grid.setItem(r,c,item('')) for c in range(3)]
  v.addWidget(btn('회의 행 추가',add));bb=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);bb.accepted.connect(dialog.accept);bb.rejected.connect(dialog.reject);v.addWidget(bb);dialog.resize(780,420)
  if dialog.exec():
   meetings=[]
   for r in range(grid.rowCount()):
    name=grid.item(r,0).text().strip();times=[x.strip() for x in grid.item(r,1).text().split(',') if x.strip()];names=[x.strip() for x in grid.item(r,2).text().split(',') if x.strip()]
    for n in names:assert_registered(n,self.term['roster'])
    if not all(re.fullmatch('[월화수목금]:[1-9]',x) for x in times):raise ValueError('회의 시간은 목:2 형태로 입력하세요.')
    if any(int(x[2:])>self.legacy.settings['periods'][x[0]] for x in times):raise ValueError('회의가 학교의 마지막 교시를 넘습니다.')
    if name and times:meetings.append(dict(code=grid.item(r,0).data(Qt.UserRole),name=name,slots=[(x[0],int(x[2:])) for x in times],teachers=names))
   E.save_meetings(self.legacy.table,self.legacy.subjects,self.legacy.settings,meetings);self.legacy.rebuild();self.mark()
 def rules_dialog(self):
  E=backend();dialog=QDialog(self);dialog.setWindowTitle('교과·특별실·대강 규칙');v=QVBoxLayout(dialog);note=QLabel('대상 교과·과목은 쉼표로 구분합니다. 동시 최대 0은 제한 없음입니다. 이동수업 분반도 포함합니다. 피하기·대강은 벌점, 동시 최대는 필수 조건입니다.');note.setWordWrap(True);v.addWidget(note);grid=table(['규칙 이름','대상 교과','대상 과목','동시 최대','동시 피하기','대강 확보'],[110,150,170,85,85,85]);v.addWidget(grid)
  def add(rule=None):
   rule=rule or dict(name='',groups=[],subjects=[],max=None,avoid=False,cover=False);r=grid.rowCount();grid.insertRow(r)
   for c,value in enumerate([rule['name'],','.join(rule['groups']),','.join(rule['subjects']),rule['max'] or 0]):grid.setItem(r,c,item(value))
   for c,key in ((4,'avoid'),(5,'cover')):box=QCheckBox();box.setChecked(rule[key]);grid.setCellWidget(r,c,box)
  for rule in self.legacy.settings['subject_rules']:add(rule)
  bar=QHBoxLayout();bar.addWidget(btn('규칙 추가',lambda:add()));bar.addWidget(btn('선택 규칙 삭제',lambda:grid.removeRow(grid.currentRow())));bar.addStretch();v.addLayout(bar);buttons=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);buttons.accepted.connect(dialog.accept);buttons.rejected.connect(dialog.reject);v.addWidget(buttons);dialog.resize(820,440)
  if dialog.exec():
   rules=[]
   for r in range(grid.rowCount()):
    values=[grid.item(r,c).text().strip() for c in range(4)];groups=[x.strip() for x in values[1].split(',') if x.strip()];subjects=[x.strip() for x in values[2].split(',') if x.strip()]
    if not values[0] or not(groups or subjects):raise ValueError('규칙 이름과 대상 교과 또는 과목을 입력하세요.')
    rules.append(E.normalize_rule(dict(name=values[0],groups=groups,subjects=subjects,max=integer(values[3],'동시 최대',0,99) or None,avoid=grid.cellWidget(r,4).isChecked(),cover=grid.cellWidget(r,5).isChecked())))
   self.legacy.settings['subject_rules']=rules;E.write_settings(self.legacy.table,self.legacy.settings);self.legacy.rebuild();self.legacy.edited();self.mark()
 def build_normal(self):
  v=self.pages[2];bar=QHBoxLayout();bar.addWidget(btn('과목 행 추가',self.add_normal));bar.addWidget(btn('선택 행 삭제',self.delete_normal));bar.addWidget(btn('다른 교과 교사 추가',lambda:self.add_extra_for_current(False)));bar.addStretch();v.addLayout(bar)
  self.normal_more=QCheckBox('교사3·4 배분 칸 펼치기');bar.addWidget(self.normal_more);self.normal_more.toggled.connect(lambda on:[self.normal_grid.setColumnHidden(c,not on) for c in range(9,13)])
  self.normal_grid=table(['학년','반','과목','교과','학점','교사1','시수1','교사2','시수2','교사3','시수3','교사4','시수4'],[45,45,120,95,45,105,45,105,45,105,45,105,45]);self.normal_grid.setItemDelegate(AllocationDelegate(self));self.normal_grid.itemChanged.connect(self.normal_changed)
  for c in range(9,13):self.normal_grid.setColumnHidden(c,True)
  v.addWidget(self.normal_grid,1);note=QLabel('교사 칸은 해당 교과 명단에서 선택하거나 자동완성으로 입력합니다. 분배 필요 과목은 모든 교사를 표시합니다. 다른 교과는 별도 추가해야 선택할 수 있습니다.');note.setWordWrap(True);v.addWidget(note)
 def normal_key(self,sheet,row):
  ws=self.legacy.subjects[sheet];return 'normal:'+sheet+':'+json.dumps([ws.cell(row,c).value for c in (1,5,3,2)],ensure_ascii=False,separators=(',',':'))
 def fill_normal(self):
  self.loading=True;self.normal_refs=[];self.normal_grid.setRowCount(0)
  for sheet in self.legacy.subject_names():
   ws=self.legacy.subjects[sheet]
   for row in range(2,ws.max_row+1):
    if not any(c.value is not None for c in ws[row]) or ws.cell(row,6).value:continue
    r=self.normal_grid.rowCount();self.normal_grid.insertRow(r);self.normal_refs.append((sheet,row));values=[ws.cell(row,c).value for c in (1,5,3,2,4,7,8,9,10,11,12,13,14)]
    for col,val in enumerate(values):self.normal_grid.setItem(r,col,item(val))
  if any(self.normal_grid.item(r,c).text() for r in range(self.normal_grid.rowCount()) for c in (9,11)):self.normal_more.setChecked(True)
  self.loading=False
 def allocation_context(self,row,moving=False):
  if moving:
   w,s=self.move_refs[row];return s['id'],s['subject'],s['bucket']
  sheet,r=self.normal_refs[row];ws=self.legacy.subjects[sheet];return self.normal_key(sheet,r),str(ws.cell(r,3).value or ''),str(ws.cell(r,2).value or '분배 필요')
 def add_extra(self,key):
  current=self.term['extras'].get(key,[]);options=[t for t in self.term['roster'] if t['name']]
  name,ok=QInputDialog.getItem(self,'다른 교과 교사 추가','학교에 등록된 교사 중 추가로 허용할 교사',[t['name']+' · '+t['bucket'] for t in options],0,False)
  if ok:
   teacher=options[[t['name']+' · '+t['bucket'] for t in options].index(name)];self.term['extras'][key]=list(set(current+[teacher['id']]));self.mark()
 def add_extra_for_current(self,moving):
  row=(self.move_grid if moving else self.normal_grid).currentRow()
  if row>=0:self.add_extra(self.allocation_context(row,moving)[0])
 def normal_changed(self,cell):
  if self.loading:return
  r,c=cell.row(),cell.column();sheet,row=self.normal_refs[r];ws=self.legacy.subjects[sheet];col=(1,5,3,2,4,7,8,9,10,11,12,13,14)[c];old=ws.cell(row,col).value
  try:
   val=cell.text().strip()
   if c in (0,1,4,6,8,10,12) and val:val=integer(val,'수업 입력',1,16 if c==1 else 3 if c==0 else 12)
   if c in (5,7,9,11):
    assert_registered(val,self.term['roster']);key,sub,dep=self.allocation_context(r)
    if val and val not in teachers_for(sub,dep,self.term['roster'],self.term['extras'].get(key,[])):raise ValueError('해당 교과 교사만 입력할 수 있습니다. 다른 교과 추가로 먼저 허용하세요.')
   ws.cell(row,col).value=val or None;self.legacy.edited();self.mark()
  except Exception as e:self.error(e);self.loading=True;cell.setText(str(old or ''));self.loading=False
 def add_normal(self):
  self.legacy.subjects['교양'].append([self.semester and 1,'분배 필요','',1,1,None]+[None]*8);self.fill_normal();self.mark()
 def delete_normal(self):
  selected=sorted({i.row() for i in self.normal_grid.selectedIndexes()},reverse=True)
  for r in selected:sheet,row=self.normal_refs[r];self.legacy.subjects[sheet].delete_rows(row)
  self.legacy.undo.clear();self.fill_normal();self.legacy.edited();self.mark()
 def build_moving(self):
  v=self.pages[3];bar=QHBoxLayout();bar.addWidget(btn('이동수업 표 가져오기',self.import_moves));bar.addWidget(btn('분반 수 초안 표 만들기',lambda:self.guarded(self.simple_dialog)));bar.addWidget(btn('학생 선택 엑셀 참고 연결',self.import_choices));bar.addStretch();v.addLayout(bar)
  self.move_summary=QLabel('이동수업 프로그램의 편성표(.moveplan/.mban)를 가져오거나 분반 수 초안로 표를 만드세요.');self.move_summary.setWordWrap(True);v.addWidget(self.move_summary)
  bar=QHBoxLayout();bar.addWidget(btn('다른 교과 교사 추가',lambda:self.add_extra_for_current(True)));bar.addWidget(btn('과목·교과 연결',lambda:self.guarded(self.map_move_course)));bar.addWidget(btn('심플 표 반·고정반',lambda:self.guarded(self.edit_wave)));bar.addWidget(btn('심플 표 두 분반 맞교환',lambda:self.guarded(self.swap_sections)));bar.addStretch();v.addLayout(bar)
  self.move_more=QCheckBox('교사2~4 배분 칸 펼치기');v.addWidget(self.move_more);self.move_more.toggled.connect(lambda on:[self.move_grid.setColumnHidden(c,not on) for c in range(9,15)])
  self.move_grid=table(['학년','차수','참여 반','과목','교과','교실','학점','교사1','시수1','교사2','시수2','교사3','시수3','교사4','시수4'],[45,90,65,110,95,45,45,105,45,105,45,105,45,105,45]);self.move_grid.setItemDelegate(AllocationDelegate(self,True));self.move_grid.itemChanged.connect(self.move_changed);self.move_grid.setSelectionMode(QAbstractItemView.ExtendedSelection)
  for c in range(9,15):self.move_grid.setColumnHidden(c,True)
  v.addWidget(self.move_grid,1)
  note=QLabel('가져온 표는 차수 구성을 유지합니다. 심플 표는 두 칸 맞교환과 본반 범위 수정을 지원합니다.');note.setWordWrap(True);v.addWidget(note)
 def fill_moves(self):
  self.loading=True;self.move_refs=[];self.move_grid.setRowCount(0)
  for w in self.term['waves']:
   for sec in w['sections']:
    r=self.move_grid.rowCount();self.move_grid.insertRow(r);self.move_refs.append((w,sec));values=[w['grade'],w['label'],','.join(map(str,w['participants'])),sec['subject'],sec['bucket'],sec['room'],w['hours']]
    for p in range(4):part=sec['teachers'][p] if p<len(sec['teachers']) else {};values.extend([part.get('teacher',''),part.get('hours','')])
    for c,val in enumerate(values):self.move_grid.setItem(r,c,item(val,c>=7))
  if any(self.move_grid.item(r,c).text() for r in range(self.move_grid.rowCount()) for c in (9,11,13)):self.move_more.setChecked(True)
  self.move_summary.setText(f'{self.semester}학기 · 이동 차수 {len(self.term["waves"])}개 · 분반 {len(self.move_refs)}개 · 학생 연결 {len(self.term["students"])}명');self.loading=False
 def move_changed(self,cell):
  if self.loading or cell.column()<7:return
  w,s=self.move_refs[cell.row()];r=cell.row();old=copy.deepcopy(s['teachers'])
  try:
   parts=[]
   for p in range(4):
    name=self.move_grid.item(r,7+p*2).text().strip();h=self.move_grid.item(r,8+p*2).text().strip()
    if name:
     assert_registered(name,self.term['roster'])
     if name not in teachers_for(s['subject'],s['bucket'],self.term['roster'],self.term['extras'].get(s['id'],[])):raise ValueError('해당 교과 교사만 입력하세요. 다른 교과는 별도 추가해야 합니다.')
    if name or h:parts.append(dict(teacher=name,hours=integer(h,'시수',1,w['hours']) if h else 0))
   s['teachers']=parts;self.term['moves_dirty']=True;self.mark()
  except Exception as e:s['teachers']=old;self.error(e);self.fill_moves()
 def import_moves(self):
  p,_=QFileDialog.getOpenFileName(self,'이동수업 편성표','','이동수업 (*.moveplan *.mban *.json)')
  if p:self.guarded(lambda:self.import_move_path(p))
 def import_move_path(self,p):
  waves,students=read_moveplan(p,self.semester,self.term);grades={w['grade'] for w in waves};combined=[s for s in self.term['students'] if int(s['grade']) not in grades]+students;validate_choice_reference(self.term,combined);self.term['waves']=[w for w in self.term['waves'] if w['grade'] not in grades]+waves;self.term['students']=combined;self.term['source']=Path(p).name;self.term['moves_dirty']=True;self.fill_moves();self.mark()
 def import_choices(self):
  p,_=QFileDialog.getOpenFileName(self,'선택과목 엑셀','','엑셀 (*.xlsx)')
  if not p:return
  grade,ok=QInputDialog.getItem(self,'대상 학년','선택 엑셀의 진급 학년',['2','3'],0,False)
  if ok:
   def read():
    rows=choices_excel(p,self.semester,int(grade));old=self.term.get('choice_reference',[]);self.term['choice_reference']=[r for r in old if int(r['grade'])!=int(grade)]+rows
    try:validate_choice_reference(self.term)
    except Exception:self.term['choice_reference']=old;raise
    self.mark();self.status.setText(f'선택 자료 {len(rows)}명 연결. 개인 시간표에는 진급 학번과 이동 분반 배정이 포함된 편성표가 추가로 필요합니다.')
   self.guarded(read)
 def map_move_course(self):
  r=self.move_grid.currentRow()
  if r<0:return
  wave,sec=self.move_refs[r];candidates=[c for c in self.term['courses'] if c['grade']==wave['grade']];options=[c['name']+' · '+c['bucket'] for c in candidates]
  value,ok=QInputDialog.getItem(self,'과목·교과 연결','시수 파일의 같은 과목을 선택합니다. 학생 선택 이름도 함께 연결합니다.',options,0,False)
  if ok:
   target=candidates[options.index(value)];old=sec['subject']
   for w in self.term['waves']:
    if w['grade']==wave['grade']:
     for s in w['sections']:
      if s['subject']==old:s['subject']=target['name'];s['bucket']=target['bucket'];s['teachers']=[]
   for st in self.term['students']:
    if int(st['grade'])==wave['grade']:st['selections'][str(self.semester)]=[target['name'] if n==old else n for n in st['selections'].get(str(self.semester),[])]
   for st in self.term.get('choice_reference',[]):
    if int(st['grade'])==wave['grade']:st['selections'][str(self.semester)]=[target['name'] if n==old else n for n in st['selections'].get(str(self.semester),[])]
   self.term['moves_dirty']=True;self.fill_moves();self.mark()
 def simple_dialog(self):
  specs=section_specs(self.term,self.annual.get('sisu_source',{}))
  if not specs:raise ValueError('시수 파일의 선택과목이 없습니다. 시작에서 시수 파일을 먼저 읽으세요.')
  dialog=QDialog(self);dialog.setWindowTitle('분반 수·차수 확인');v=QVBoxLayout(dialog);note=QLabel('분반 수·차수를 확인하세요. 혼합 학점 선택군은 학점별 차수를 별도로 지정합니다. 학생 선택 가능성을 보장하는 표는 아닙니다.');note.setWordWrap(True);v.addWidget(note);grid=table(['학년','선택군','과목','학점','분반 수','차수'],[65,155,220,60,80,65]);grid.setRowCount(len(specs))
  for r,s in enumerate(specs):
   for c,value in enumerate([s['grade'],s['block'],s['name'],s['hours'],s['sections'],s['periods']]):grid.setItem(r,c,item(value,c in (4,5)))
  group_rows=defaultdict(list)
  for r,s in enumerate(specs):group_rows[s['grade'],s['block'],s['hours']].append(r)
  for rows in group_rows.values():
   if len(rows)>1:grid.setSpan(rows[0],5,len(rows),1)
  v.addWidget(grid);split=QCheckBox('차수보다 분반이 많은 과목은 본반 범위를 나누어 차수 분리');v.addWidget(split);bb=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);bb.accepted.connect(dialog.accept);bb.rejected.connect(dialog.reject);v.addWidget(bb);dialog.resize(810,580)
  if dialog.exec():
   for r,s in enumerate(specs):s['sections']=integer(grid.item(r,4).text(),'분반 수',0,100);s['periods']=integer(grid.item(group_rows[s['grade'],s['block'],s['hours']][0],5).text(),'차수',1,10)
   self.term['waves']=make_simple(self.term,self.annual['sisu_source'],specs,split.isChecked());self.term['students']=[];self.term['moves_dirty']=True;self.fill_moves();self.mark()
 def edit_wave(self):
  r=self.move_grid.currentRow()
  if r<0:return
  w,s=self.move_refs[r]
  if w.get('imported'):raise ValueError('가져온 편성표의 차수 구성은 보존합니다. 구성 변경은 이동수업 프로그램에서 하세요.')
  dialog=QDialog(self);dialog.setWindowTitle('심플 표 · 참여 반과 선택 분반');form=QFormLayout(dialog);homes=QLineEdit(','.join(map(str,w['participants'])));fixedbox=spin(0,self.term['settings']['class_counts'][str(w['grade'])],s.get('fixed') or 0);room=spin(1,60,s['room']);fixedbox.valueChanged.connect(lambda value:room.setValue(value) if value else None);form.addRow('차수 참여 반(쉼표)',homes);form.addRow('선택 분반 고정반(0=없음)',fixedbox);form.addRow('선택 분반 교실 번호',room);buttons=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);buttons.accepted.connect(dialog.accept);buttons.rejected.connect(dialog.reject);form.addRow(buttons)
  if dialog.exec():
   participants=[integer(x.strip(),'참여 반',1,self.term['settings']['class_counts'][str(w['grade'])]) for x in homes.text().split(',') if x.strip()];fixed=fixedbox.value()
   if not participants or len(set(participants))!=len(participants):raise ValueError('참여 반은 중복 없이 입력하세요.')
   if any((fixed if sec is s else sec.get('fixed')) and (fixed if sec is s else sec['fixed']) not in participants for sec in w['sections']):raise ValueError('고정반은 참여 반 안에 있어야 합니다.')
   if any(sec is not s and sec['room']==room.value() for sec in w['sections']):raise ValueError('같은 차수에서 교실을 중복해서 쓸 수 없습니다.')
   w['participants']=participants;s['fixed']=fixed or None;s['room']=room.value()
   for sec in w['sections']:sec['allowed']=[sec['fixed']] if sec.get('fixed') else participants
   self.term['moves_dirty']=True;self.fill_moves();self.mark()
 def swap_sections(self):
  rows=sorted({i.row() for i in self.move_grid.selectedIndexes()})
  if len(rows)!=2:raise ValueError('맞교환할 분반 두 행을 선택하세요.')
  (a,x),(b,y)=[self.move_refs[r] for r in rows]
  if a.get('imported') or b.get('imported'):raise ValueError('분반 수 초안에서 만든 표만 여기서 맞교환합니다.')
  if a['grade']!=b['grade'] or a['hours']!=b['hours']:raise ValueError('같은 학년·학점 분반끼리 맞교환하세요.')
  for k in ('subject','bucket','teachers'):x[k],y[k]=y[k],x[k]
  self.term['moves_dirty']=True;self.fill_moves();self.mark()
 def build_solver_pages(self):
  v=self.pages[4];bar=QHBoxLayout();bar.addWidget(btn('사전점검',lambda:self.guarded(self.preflight)));bar.addWidget(btn('전체 새 편성',lambda:self.guarded(self.run_fresh)));bar.addWidget(btn('편성 중단',self.legacy.stop));self.solver_mode=QComboBox();self.solver_mode.addItems(['사전점검 결과','편성 진행']);self.solver_mode.currentIndexChanged.connect(lambda n:self.show_legacy(5 if n==0 else 6,4));bar.addWidget(self.solver_mode);v.addLayout(bar);note=QLabel('전체 새 편성: 일반수업 위치 고정을 모두 해제합니다. 교사 배정·금지·이동 차수 잠금은 유지합니다. 기존 일반수업 고정을 유지하려면 6번 탭에서 부분 재편성하세요.');note.setWordWrap(True);v.addWidget(note);self.legacy_holders={4:QVBoxLayout(),5:QVBoxLayout(),6:QVBoxLayout()};v.addLayout(self.legacy_holders[4],1)
  v=self.pages[5];bar=QHBoxLayout();bar.addWidget(btn('선택 칸 비우기',lambda:self.guarded(self.clear_cells)));bar.addWidget(btn('선택 반 일반수업 고정 해제',lambda:self.guarded(self.clear_class_rows)));bar.addWidget(btn('고정 유지 · 부분 재편성',lambda:self.guarded(self.run)));v.addLayout(bar);v.addLayout(self.legacy_holders[5],1)
 def build_result(self):
  v=self.pages[6];bar=QHBoxLayout();bar.addWidget(btn('연간 저장',self.save));bar.addWidget(btn('현재 학기 .mandu 내보내기',self.export_native));bar.addWidget(btn('결과 엑셀 내보내기',self.export_result_copy));self.per_page=QComboBox();self.per_page.addItems(['A4 한 장 6명','A4 한 장 8명']);bar.addWidget(self.per_page);bar.addWidget(btn('2·3학년 개인 시간표 출력',lambda:self.guarded(self.personal)));v.addLayout(bar);self.compare=QLabel();self.compare.setWordWrap(True);v.addWidget(self.compare);v.addLayout(self.legacy_holders[6],1)
 def navigate(self,index):
  if index<0:return
  self.stack.setCurrentIndex(index);self.update_heading()
  if index==2:self.fill_normal()
  if index==3:self.fill_moves()
  if index in (4,5,6):self.show_legacy({4:5 if self.solver_mode.currentIndex()==0 else 6,5:4,6:7}[index],index)
  if index==6:self.compare.setText('2학기는 연결된 1학기 교사의 부담을 약하게 반영합니다. 교시 기회가 다른 육아시간 사용자는 가능한 교시 비율로 보정합니다. 학기 간 점수·교시 경험은 결과 엑셀에도 기록합니다.')
 def show_legacy(self,mode,page):
  self.reparenting=True
  self.legacy.setParent(self.stack.widget(page));self.legacy.setWindowFlags(Qt.Widget);self.legacy_holders[page].addWidget(self.legacy);self.legacy.nav.setCurrentRow(mode);self.legacy.nav.hide();self.legacy.show();self.reparenting=False
 def legacy_navigation(self,index):
  if getattr(self,'reparenting',False) or self.loading:return
  mapping={0:0,1:1,2:2,3:3,4:5,5:4,6:4,7:6}
  if index in mapping:
   if index in (5,6):self.solver_mode.blockSignals(True);self.solver_mode.setCurrentIndex(index-5);self.solver_mode.blockSignals(False)
   self.nav.setCurrentRow(mapping[index])
 def update_heading(self):self.heading.setText(f'{self.annual.get("school") or "만두 시간표만들기"} · {self.annual["year"]}학년도 {self.semester}학기 · {STEPS[max(0,self.nav.currentRow())]}')
 def refresh_allocations(self):self.fill_normal();self.fill_moves()
 def stash(self):
  if self.loading:return
  sync_roster(self.term,self.legacy.table,self.legacy.subjects);encode_books(self.term,self.legacy.table,self.legacy.subjects)
  if getattr(self.legacy,'result_path',None):self.term['result']=str(self.legacy.result_path)
  if self.term.get('result') and Path(self.term['result']).is_file():self.term['metrics']=result_metrics(self.term['result'],self.term['roster'],self.term['settings'])
 def restore_active(self):
  self.loading=True;E=backend();a,b=decode_books(self.term);sync_roster(self.term,a,b);self.legacy.table,self.legacy.subjects=a,b;self.legacy.settings=E.read_settings(a)[0];self.legacy.undo.clear();self.legacy.rebuild();self.legacy.result_paths=[];self.legacy.result_list.clear();self.legacy.project_path=None
  self.school_name.setText(self.annual['school']);self.year.setValue(self.annual['year'])
  for g in ('1','2','3'):
   self.class_spins[g].setValue(self.legacy.settings['class_counts'][g]);self.activity_edits[g].setText(','.join(self.legacy.settings['activities'][g]))
   for j,d in enumerate(DAYS):self.period_grid.setItem(int(g)-1,j+1,item(self.term['grade_periods'][g][d]))
  self.lunch.setValue(self.legacy.settings.get('lunch_after',4));self.pe.setValue(self.legacy.settings.get('pe_max',2));self.care_last.setCurrentText(self.legacy.settings.get('childcare_last','7교시'));self.block_names.setText(','.join(x for x in self.legacy.settings.get('block_labels',[]) if x!='수업없음'));self.history_weight.setValue(self.annual.get('history_weight',1));self.loading=False;self.fill_roster();self.fill_normal();self.fill_moves()
  if self.term.get('result') and Path(self.term['result']).is_file():self.legacy.add_result(self.term['result'])
  self.update_heading()
 def switch_term(self,index):
  if self.loading:return
  if self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning:
   self.error(ValueError('편성 중에는 학기를 바꿀 수 없습니다. 먼저 편성을 중단하세요.'));self.term_box.blockSignals(True);self.term_box.setCurrentIndex(self.semester-1);self.term_box.blockSignals(False);return
  self.stash();self.semester=index+1;self.annual['active']=self.semester;self.restore_active();self.mark();self.navigate(max(0,self.nav.currentRow()))
 def save(self):
  def work():
   self.stash();p=self.path
   if not p:p,_=QFileDialog.getSaveFileName(self,'두 학기 연간 작업 저장',f'{self.annual["school"] or "학교"}_{self.annual["year"]}.manduy','연간 시간표 (*.manduy)')
   if p:save_annual(p,self.annual);self.path=str(p);self.changed=False;self.setWindowTitle(Path(p).name+' · 만두 시간표만들기 4.0');self.status.setText('두 학기 입력·교사 연결·결과를 파일 하나에 저장했습니다.')
  self.guarded(work)
 def open(self):
  p,_=QFileDialog.getOpenFileName(self,'연간 작업 열기','','연간 시간표 (*.manduy)')
  if p:self.guarded(lambda:self.open_path(p))
 def open_path(self,p):
  self.annual=load_annual(p,self.legacy.tmp);self.path=str(p);self.semester=integer(self.annual.get('active',1),'학기',1,2);self.term_box.blockSignals(True);self.term_box.setCurrentIndex(self.semester-1);self.term_box.blockSignals(False);self.restore_active();self.changed=False;self.nav.setCurrentRow(1)
 def import_native(self):
  p,_=QFileDialog.getOpenFileName(self,'기존 시간표 가져오기','','기존 시간표 (*.mandu)')
  if p:self.guarded(lambda:self.import_native_path(p))
 def import_native_path(self,p):
  E=backend();a,b,meta=E.load_project(p);s=E.read_settings(a)[0];s['semester']=self.semester;E.write_settings(a,s);term=empty_term(self.semester,s['class_counts']);term['settings']=s;term['roster']=[dict(id=uid(),name=r['name'],bucket=roster_bucket(r),target=r.get('target') or 19,childcare=r.get('childcare','없음'),childcare_days=r.get('childcare_days',''),link='',auto_link=True,note=r.get('note','')) for r in E.read_roster(b)[0]];encode_books(term,a,b);self.annual['terms'][str(self.semester)]=term;self.annual['school']=s['school_name'];self.annual['year']=s['year'];self.restore_active();self.mark();self.nav.setCurrentRow(2)
 def validate_allocations(self):
  if any(not t['name'] for t in self.term['roster']):raise ValueError('학교 정보에 이름이 비어 있는 교사가 있습니다. 교사 이름을 먼저 등록하세요.')
  for sheet,row in self.normal_refs:
   ws=self.legacy.subjects[sheet];h=integer(ws.cell(row,4).value,'과목 학점',1,12);parts=[];key=self.normal_key(sheet,row);sub=str(ws.cell(row,3).value or '');dep=str(ws.cell(row,2).value or '분배 필요')
   if not sub:raise ValueError('반별 과목명이 비어 있습니다.')
   for p in range(4):
    name=str(ws.cell(row,7+p*2).value or '').strip();value=ws.cell(row,8+p*2).value
    if name or value:
     assert_registered(name,self.term['roster'])
     if not name or name not in teachers_for(sub,dep,self.term['roster'],self.term['extras'].get(key,[])):raise ValueError(sub+': 담당 교과·교사를 확인하세요.')
     parts.append(integer(value,'담당 시수',1,h))
   if sum(parts)!=h:raise ValueError(f'{ws.cell(row,1).value}-{ws.cell(row,5).value} {sub}: 교사 시수 합계가 {h}여야 합니다.')
  validate_moves(self.term);validate_choice_reference(self.term)
 def prepare(self):
  self.legacy.check_timer.stop()
  with ENGINE_LOCK:return self.prepare_locked()
 def prepare_locked(self):
  self.stash();self.fill_normal();self.validate_allocations();self.apply_grade_limits();E=backend()
  if self.term.get('moves_dirty') and not self.term.get('native_moves_preserved'):
   occurrences=compile_moves(self.term,self.legacy.table,self.legacy.subjects)
   if not movement_placed(self.legacy.table,occurrences):
    for row in self.legacy.table['Sheet1'].iter_rows(min_row=2):
     for cell in row[1:]:
      if E.is_ascii_move_code(str(cell.value or '')) and not E.is_meeting_code(str(cell.value or '')):cell.value=None
    seed_movements(self.term,self.legacy.table,self.legacy.subjects)
   self.term['moves_dirty']=False;self.legacy.settings=E.read_settings(self.legacy.table)[0]
  self.stash();write_json_sheet(self.legacy.table,'연간참고',history_context(self.annual,self.semester));self.legacy.rebuild();self.legacy.edited();self.mark()
 def preflight(self):
  self.prepare();self.nav.setCurrentRow(4);self.solver_mode.setCurrentIndex(0);self.legacy.begin_check();self.status.setText('입력 오류·시수·교사·이동 차수 검사를 진행합니다. 전체 배치 가능성은 편성 실행에서 계산합니다.')
 def run(self):
  self.prepare();self.nav.setCurrentRow(4);self.solver_mode.setCurrentIndex(1);self.legacy.start(False,False)
 def process_done(self,code,status):
  backend().App.process_done(self.legacy,code,status)
  if code==0 and not getattr(self.legacy,'run_kind',False) and self.legacy.result_paths:
   self.term['result']=str(self.legacy.result_paths[-1]);self.legacy.result_to_fixed(self.term['result']);self.stash();self.term['metrics']=result_metrics(self.term['result'],self.term['roster'],self.legacy.settings);self.term['result_signature']=work_signature(self.term,self.legacy.table,self.legacy.subjects);self.add_comparison();self.mark();self.status.setText('전체 편성 완료. 수정 단계에서 고정·금지·선택 반 해제 후 다시 편성할 수 있습니다.');self.nav.setCurrentRow(6)
 def add_comparison(self):
  path=self.term.get('result')
  if not path or not Path(path).exists():return
  history=history_context(self.annual,self.semester)['history'];wb=load_workbook(path);name='학기간_비교'
  if name in wb:wb.remove(wb[name])
  ws=wb.create_sheet(name);ws.append(['현재 교사','연결된 1학기 교사','1학기 벌점','2학기 벌점','1학기 1교시','현재 1교시','1학기 7교시','현재 7교시','1학기 4교시','현재 4교시','1학기 5교시','현재 5교시','1학기 금 마지막','현재 금 마지막'])
  first={t['id']:t['name'] for t in self.annual['terms']['1']['roster']}
  for t in self.term['roster']:
   now=self.term['metrics'].get(t['name'],{});old=history.get(t['name'],{});row=[t['name'],first.get(t.get('link'),'') if self.semester==2 else '',old.get('score'),now.get('score')]
   for p in ('1','7','4','5'):row.extend([old.get('counts',{}).get(p),now.get('counts',{}).get(p)])
   row.extend([old.get('friday_last'),now.get('friday_last')]);ws.append(row)
  backend().style_sheet(ws);wb.save(path);wb.close()
 def clear_cells(self):
  view=self.legacy.fixed
  if view:self.legacy.paint(view,view.selectedIndexes(),'');self.mark()
 def clear_class_rows(self):
  E=backend();view=self.legacy.fixed
  if not view:return
  model=view.model();rows={model.actual(i)[0] for i in view.selectedIndexes()};before=self.legacy.snapshot_books()
  for r in rows:
   for cell in model.ws[r][1:]:
    text=str(cell.value or '')
    if text and not E.is_ascii_move_code(text) and text not in self.legacy.block_labels() and text not in self.legacy.roster_names():cell.value=None
  self.legacy.push_books('선택 반 일반수업 고정 해제',before);self.mark()
 def export_native(self):
  p,_=QFileDialog.getSaveFileName(self,'현재 학기 편집 파일',f'{self.annual["school"]}_{self.semester}학기.mandu','시간표 (*.mandu)')
  if p:self.guarded(lambda:backend().save_project(p,self.legacy.table,self.legacy.subjects,dict(generator='만두4.0',semester=self.semester),backup=True))
 def export_result_copy(self):
  src=self.term.get('result')
  if not src:self.error(ValueError('편성 결과가 없습니다.'));return
  p,_=QFileDialog.getSaveFileName(self,'결과 엑셀 저장',f'{self.annual["school"]}_{self.semester}학기_시간표.xlsx','엑셀 (*.xlsx)')
  if p:
   import shutil
   self.guarded(lambda:shutil.copy2(src,p))
 def personal(self):
  self.stash();src=self.term.get('result')
  if not src:raise ValueError('현재 학기를 편성한 뒤 출력하세요.')
  if self.term.get('result_signature') and self.term['result_signature']!=work_signature(self.term,self.legacy.table,self.legacy.subjects):raise ValueError('현재 입력이 마지막 결과와 다릅니다. 다시 편성한 뒤 학생 시간표를 출력하세요.')
  if not self.term['students']:raise ValueError('학생·진급 학번·분반 연결이 포함된 이동수업 파일을 가져와야 합니다.')
  p=QFileDialog.getExistingDirectory(self,'학생 개인 시간표 저장 폴더')
  if p:files=export_personal(self.term,src,p,6 if self.per_page.currentIndex()==0 else 8);self.status.setText('학생 개인 시간표 저장: '+' / '.join(Path(f).name for f in files))
 def closeEvent(self,event):
  if self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning:self.legacy.stop();self.error(ValueError('편성 중단이 끝난 뒤 종료하세요.'));event.ignore();return
  if self.changed and not self.test_mode:
   answer=QMessageBox.question(self,'저장하지 않은 작업','연간 작업을 저장하고 종료할까요?',QMessageBox.Save|QMessageBox.Discard|QMessageBox.Cancel,QMessageBox.Save)
   if answer==QMessageBox.Cancel:event.ignore();return
   if answer==QMessageBox.Save:
    self.save()
    if self.changed:event.ignore();return
  self.legacy.dirty=False;self.legacy.closing=False;self.legacy.close();event.accept()




from PySide6.QtGui import QFontDatabase
from PySide6.QtWidgets import QToolButton,QMenu,QSizePolicy,QTableView

def windows_font_family():
 available=set(QFontDatabase.families())
 return next((n for n in ('맑은 고딕','Malgun Gothic','NanumGothic','Noto Sans CJK KR') if n in available),QFontDatabase.systemFont(QFontDatabase.GeneralFont).family())

def apply_windows_font(app,points=10):
 family=windows_font_family();QFont.insertSubstitution('맑은 고딕',family);app.setFont(QFont(family,points));style=app.property('mandu_windows_base_style') or app.styleSheet();app.setProperty('mandu_windows_base_style',style)
 app.setStyleSheet(style+'QPushButton,QToolButton{padding:4px 7px;min-height:23px;} QLineEdit,QSpinBox,QComboBox{min-height:24px;} QTableView{font-size:'+str(points)+'pt;} QHeaderView::section{padding:4px 3px;} QListWidget::item{padding:7px 4px;}')

def configure_windows_backend(E):
 if getattr(E,'WINDOWS_EXCEL_BUILD',False):return
 E.WINDOWS_EXCEL_BUILD=True;E.PROGRAM_NAME='만두 시간표만들기 4.0 · Windows';E.CREDIT=f'{E.PROGRAM_NAME} · 제작자 {E.AUTHOR}';original=E.configure_application
 def configure(app,size=None):
  original(app,size);app.setProperty('mandu_windows_base_style',app.styleSheet());points=int(E.QSettings('Mandu','TimetableAnnual3Windows').value('font_points',10));apply_windows_font(app,points if points in (9,10,11) else 10)
 E.configure_application=configure
 read_original=E.read_template
 def strict_read(kind,*args,**kwargs):
  parsed=read_original(kind,*args,**kwargs)
  for record in parsed['records']:
   if record.get('_unknown'):raise ValueError('학교 정보에 없는 교사입니다: '+', '.join(sorted(record['_unknown']))+'\n2. 학교·교사에서 먼저 등록하세요.')
   if record.get('_errors'):
    cell,column,reason=record['_errors'][0];raise ValueError(f'{cell} {column}: {reason}')
  return parsed
 E.read_template=strict_read
 template_original=E.build_template
 def readable_template(kind,*args,**kwargs):
  book=template_original(kind,*args,**kwargs)
  if kind=='고정배치':
   sheet=book['고정배치'];sheet.freeze_panes='B2';sheet.row_dimensions[1].height=30
   for col in range(2,sheet.max_column+1):sheet.column_dimensions[get_column_letter(col)].width=22
   for row in sheet.iter_rows(min_row=2):
    sheet.row_dimensions[row[0].row].height=44
    for cell in row:cell.alignment=Alignment(horizontal='center' if cell.column==1 else 'left',vertical='center',wrap_text=True)
  return book
 E.build_template=readable_template

class WindowsLayoutWindow(UpgradeWindow):
 def __init__(self,test_mode=False):
  configure_windows_backend(backend());super().__init__(test_mode=test_mode);self._windows_ready=False;self._font_points=int(QApplication.font().pointSizeF());self.heading.setWordWrap(True);self.heading.setStyleSheet('font-size:17px;font-weight:bold;color:#244a60');self.status.setMaximumHeight(58);self._windows_header();self._flow_rows();self._wrap_pages();self.roster_grid.setMinimumHeight(180)
  for c,width in enumerate((140,125,85,160,100,185,180)):self.roster_grid.setColumnWidth(c,width)
  self.roster_grid.horizontalHeader().setStretchLastSection(True);self._windows_ready=True;self._tune_legacy();self.setMinimumSize(800,560);self._windows_set_font(self._font_points);self.fit_screen();self.update_heading()
 def _windows_header(self):
  root=self.centralWidget().layout();old=root.takeAt(0).layout();widgets=[]
  while old.count():
   part=old.takeAt(0)
   if part.widget():widgets.append(part.widget())
  old.deleteLater();header=QWidget();v=QVBoxLayout(header);v.setContentsMargins(0,0,0,0);row=QHBoxLayout();row.addWidget(self.heading,1);row.addWidget(widgets[1]);row.addWidget(self.term_box);v.addLayout(row);row=QHBoxLayout();row.addWidget(QLabel('Windows · 엑셀 양식 입력 지원'));row.addStretch();row.addWidget(QLabel('글자'));self.font_box=QComboBox()
  for p in (9,10,11):self.font_box.addItem(str(p)+'pt',p)
  self.font_box.setCurrentIndex(max(0,self.font_box.findData(self._font_points)));self.font_box.currentIndexChanged.connect(lambda:self._windows_set_font(self.font_box.currentData()));row.addWidget(self.font_box)
  for widget in widgets[3:]:row.addWidget(widget)
  v.addLayout(row);root.insertWidget(0,header)
 def _flow_rows(self):
  layouts=list(self.pages)+[self.school_tabs.widget(0).layout()]
  for layout in layouts:
   for n in range(layout.count()-1,-1,-1):
    row=layout.itemAt(n).layout()
    if not isinstance(row,QHBoxLayout):continue
    widgets=[row.itemAt(i).widget() for i in range(row.count()) if row.itemAt(i).widget()]
    if not widgets or any(isinstance(w,(QLineEdit,QSpinBox)) for w in widgets):continue
    layout.takeAt(n);container=QWidget();flow=backend().FlowLayout(container,5)
    while row.count():
     part=row.takeAt(0)
     if part.widget():flow.addWidget(part.widget())
    row.deleteLater();layout.insertWidget(n,container)
 def _wrap_pages(self):
  self._wrapped_pages=[self.stack.widget(i) for i in range(self.stack.count())]
  for page in self._wrapped_pages:self.stack.removeWidget(page)
  for page in self._wrapped_pages:
   page.setMinimumSize(0,0);scroll=QScrollArea();scroll.setWidgetResizable(True);scroll.setFrameShape(QScrollArea.NoFrame);scroll.setMinimumSize(0,0);scroll.setWidget(page);self.stack.addWidget(scroll)
   for label in page.findChildren(QLabel):
    if not label.pixmap():label.setWordWrap(True)
 def _windows_set_font(self,points):
  points=points if points in (9,10,11) else 10;self._font_points=points;apply_windows_font(QApplication.instance(),points);font=QApplication.font()
  for grid in self.findChildren(QTableView):grid.setFont(font);grid.verticalHeader().setDefaultSectionSize(max(32,points*3+2));grid.horizontalHeader().setMinimumHeight(30)
  for i in range(self.nav.count()):self.nav.item(i).setSizeHint(QSize(155,40 if points<11 else 44))
  backend().QSettings('Mandu','TimetableAnnual3Windows').setValue('font_points',points)
 def fit_screen(self):
  screen=self.screen() or QApplication.primaryScreen()
  if screen:
   r=screen.availableGeometry();self.resize(max(800,min(1440,r.width()-32)),max(560,min(900,r.height()-48)));self.move(r.x()+(r.width()-self.width())//2,r.y()+(r.height()-self.height())//2)
 def resizeEvent(self,event):
  super().resizeEvent(event)
  if getattr(self,'_windows_ready',False):self.nav.setFixedWidth(180 if self.width()>=1400 else 165)
 def _tune_legacy(self):
  self.legacy.nav.hide();self.legacy.saved_label.hide();self.legacy.school_title.hide();self.legacy.recommend_button.hide();self.legacy.move_mode_note.hide()
 def restore_active(self):
  super().restore_active()
  if getattr(self,'_windows_ready',False):self._tune_legacy();self.legacy.edited()
 def show_legacy(self,mode,page):
  if not getattr(self,'_windows_ready',False):return super().show_legacy(mode,page)
  self.reparenting=True;self.legacy.setParent(self._wrapped_pages[page]);self.legacy.setWindowFlags(Qt.Widget);self.legacy_holders[page].addWidget(self.legacy);self.legacy.nav.setCurrentRow(mode);self._tune_legacy();self.legacy.show();self.reparenting=False
 def save(self):
  self.setFocus(Qt.OtherFocusReason);super().save()

# 교과별 교사명·필터·차수별 편성표
from PySide6.QtGui import QColor,QBrush

def teacher_placeholder_prefix(bucket):
 value=str(bucket or '교사').strip();detail=re.fullmatch(r'(사회|과학)\((.+)\)',value)
 if detail:value=detail[1] if detail[2]=='공통' else detail[2]
 value={'진로전담교사':'진로','진로진학상담':'진로','분배 필요':'분배'}.get(value,value)
 if value.endswith('과'):value=value[:-1]
 value=re.sub(r'[^가-힣A-Za-z0-9]','',value) or '교사'
 return value[:16]

def fill_placeholder_teachers(annual):
 changed=set();fresh={};books={}
 for sem,term in annual['terms'].items():
  if term.get('result_signature'):
   a,b=decode_books(term);books[sem]=(a,b);fresh[sem]=term['result_signature']==work_signature(term,a,b)
  used={t['name'] for t in term['roster'] if t['name']}
  for teacher in term['roster']:
   if teacher['name']:continue
   prefix=teacher_placeholder_prefix(teacher['bucket']);number=1
   while prefix+str(number) in used:number+=1
   name=prefix+str(number);problem=backend().teacher_name_problem(name)
   if problem:raise ValueError(problem)
   teacher['name']=name;teacher['placeholder_name']=name;used.add(name);changed.add(sem)
 one=annual['terms']['1']['roster'];two={t['name']:t for t in annual['terms']['2']['roster'] if t['name']}
 for teacher in one:
  match=two.get(teacher['name'])
  if match and teacher.get('auto_link',True) and match.get('auto_link',True) and not teacher.get('link') and not match.get('link'):
   teacher['link']=match['id'];match['link']=teacher['id'];changed.update(('1','2'))
 for sem in changed:
  term=annual['terms'][sem];a,b=books.get(sem) or decode_books(term);sync_roster(term,a,b);encode_books(term,a,b)
  if fresh.get(sem):term['result_signature']=work_signature(term,a,b)
 return changed

_manual_import_sisu=import_sisu
def import_sisu(annual,preview,classes):
 _manual_import_sisu(annual,preview,classes);fill_placeholder_teachers(annual)

_simple_sections=make_simple
def make_simple(term,source,specs,allow_split=False):
 waves=_simple_sections(term,source,specs,allow_split);cohorts={};pools={}
 for wave in waves:
  key=(wave['grade'],tuple(wave['participants']));cohorts[key]=max(cohorts.get(key,0),len(wave['sections'])-len(wave['participants']))
 for grade in (1,2,3):
  room=term['settings']['class_counts'][str(grade)]+1
  for key in sorted(k for k in cohorts if k[0]==grade):
   count=max(0,cohorts[key]);pools[key]=list(range(room,room+count));room+=count
  if room>61:raise ValueError(f'{grade}학년: 가상 교실이 60개를 넘습니다. 차수·분반 수를 확인하세요.')
 for wave in waves:
  grade=wave['grade'];rooms=list(wave['participants'])+pools[grade,tuple(wave['participants'])]
  for section,room in zip(wave['sections'],rooms):section['room']=room
  wave['label']=f'{grade}학년 '+wave['label']+f' · {wave["hours"]}학점'
 return waves

def compact_homes(homes):
 homes=sorted(set(map(int,homes)))
 return f'{homes[0]}~{homes[-1]}반' if homes and homes==list(range(homes[0],homes[-1]+1)) else ','.join(map(str,homes))+'반'

def wave_caption(wave):
 text=str(wave['label']);return text if text.startswith(f'{wave["grade"]}학년') else f'{wave["grade"]}학년 '+text

def wave_row_title(wave):
 text=re.sub(r'^'+str(wave['grade'])+r'학년\s*','',str(wave['label']));text=re.sub(r'\s*·\s*\d+학점$','',text)
 codes='·'.join(wave.get('_display_codes',[]));rooms=compact_homes(sorted({int(s['room']) for s in wave['sections']})).replace('반','실')
 return f'{wave["grade"]}학년 · {text}\n{wave["hours"]}학점 · 참여 {compact_homes(wave["participants"])}'

def course_color(bucket):
 for prefix,color in (('국어','#f9e6e8'),('수학','#e2edf9'),('영어','#e2f1e9'),('사회','#fff0d9'),('과학','#ece8fa')):
  if str(bucket).startswith(prefix):return color
 return '#edf1f4'

def populate_wave_matrix(grid,waves):
 grid.clear();rooms=sorted({int(s['room']) for w in waves for s in w['sections']});grid.setRowCount(len(waves));grid.setColumnCount(len(rooms));grid.setHorizontalHeaderLabels([f'{room}실' for room in rooms]);grid.setEditTriggers(QAbstractItemView.NoEditTriggers);grid.setSelectionBehavior(QAbstractItemView.SelectItems);grid.setSelectionMode(QAbstractItemView.ExtendedSelection);grid.setWordWrap(True);grid.verticalHeader().setMinimumWidth(180);grid.verticalHeader().setMaximumWidth(210)
 index={room:n for n,room in enumerate(rooms)}
 # 13인치 화면에서도 보통의 8개 교실은 한 화면에 보이도록 폭을 나눈다.
 # 교실이 많아지면 100px을 유지하고 가로 스크롤로 확인한다.
 grid.horizontalHeader().setMinimumSectionSize(90);grid.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
 for r,wave in enumerate(waves):
  title=item(wave_row_title(wave),False);title.setToolTip(wave_caption(wave));title.setBackground(QColor('#dfebf6' if wave['grade']==2 else '#e4eee5' if wave['grade']==3 else '#f2e8d7'));grid.setVerticalHeaderItem(r,title);height=max(86,36+19*max((len(s.get('teachers',[])) for s in wave['sections']),default=1));grid.setRowHeight(r,min(150,height))
  for c in range(len(rooms)):
   empty=item('—',False);empty.setBackground(QColor('#f5f7f9'));empty.setForeground(QColor('#abb7c0'));empty.setTextAlignment(Qt.AlignCenter);grid.setItem(r,c,empty)
  for section in wave['sections']:
   parts=section.get('teachers',[]);lines=[section['subject']]+([f'{p["teacher"] or "교사 미정"} {p["hours"]}시수' for p in parts] if parts else ['교사 배정 전'])
   if section.get('fixed'):lines.append(f'본반 {section["fixed"]} 고정')
   value=item('\n'.join(lines),False);value.setData(Qt.UserRole,(wave['id'],section['id']));value.setBackground(QColor(course_color(section['bucket'])));value.setTextAlignment(Qt.AlignCenter);value.setToolTip(wave_caption(wave)+f'\n{wave["hours"]}학점 / {section["room"]}실 / '+compact_homes(section.get('allowed',wave['participants']))+'\n'+'\n'.join(lines));grid.setItem(r,index[int(section['room'])],value)

def populate_subject_distribution(grid,waves):
 names=sorted({s['subject'] for w in waves for s in w['sections']});grid.clear();grid.setRowCount(len(waves));grid.setColumnCount(len(names));grid.setHorizontalHeaderLabels(names);grid.setEditTriggers(QAbstractItemView.NoEditTriggers);grid.verticalHeader().setMinimumWidth(205);grid.verticalHeader().setMaximumWidth(240)
 for c in range(len(names)):grid.setColumnWidth(c,115)
 for r,wave in enumerate(waves):
  grid.setVerticalHeaderItem(r,item(wave_row_title(wave),False));grid.setRowHeight(r,72);counts=Counter(s['subject'] for s in wave['sections'])
  for c,name in enumerate(names):
   count=counts[name];value=item(f'{count}분반' if count else '—',False);value.setTextAlignment(Qt.AlignCenter)
   if count:value.setBackground(QColor('#dcecf7'))
   grid.setItem(r,c,value)

class TeacherAllocationDialog(QDialog):
 def __init__(self,owner,wave,section):
  super().__init__(owner);self.owner=owner;self.wave=wave;self.section=section;self.setWindowTitle(f'{wave["grade"]}학년 {section["subject"]} · 복수 교사 시수 배분');v=QVBoxLayout(self);text=QLabel(wave_caption(wave)+f' / {section["room"]}실 / 총 {wave["hours"]}학점\n교사를 여러 명 추가할 수 있습니다. 예: 3학점 = 교사A 2시수 + 교사B 1시수');text.setWordWrap(True);v.addWidget(text);self.grid=table(['담당 교사','담당 시수'],[285,120]);self.grid.setMinimumHeight(180);v.addWidget(self.grid);bar=QHBoxLayout();self.add_button=btn('교사 추가',lambda:self.add_teacher());bar.addWidget(self.add_button);bar.addWidget(btn('선택 교사 삭제',self.remove_teacher));v.addLayout(bar);self.total=QLabel();self.total.setWordWrap(True);v.addWidget(self.total);self.buttons=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);self.buttons.button(QDialogButtonBox.Ok).setText('배분 적용');self.buttons.accepted.connect(self.accept);self.buttons.rejected.connect(self.reject);self.buttons.button(QDialogButtonBox.Cancel).setText('취소');v.addWidget(self.buttons);self.parts=[]
  for part in section.get('teachers',[]) or [dict(teacher='',hours=wave['hours'])]:self.add_teacher(part)
  self.resize(570,390);self.update_total()
 def add_teacher(self,part=None):
  r=self.grid.rowCount()
  if r>=min(self.wave['hours'],4 if self.section.get('fixed') else self.wave['hours']):return
  part=part or dict(teacher='',hours=1);self.grid.insertRow(r);picker=TeacherPicker(self.owner,self.section['id'],self.section['subject'],self.section['bucket'],self.grid);picker.setCurrentText(part['teacher']);picker.currentTextChanged.connect(self.update_total)
  def choose(text):
   if text=='＋ 다른 교과 교사 추가…':self.owner.add_extra(self.section['id']);picker.refresh();picker.setCurrentText('');self.update_total()
  picker.textActivated.connect(choose);self.grid.setCellWidget(r,0,picker);hours=spin(1,self.wave['hours'],max(1,int(part.get('hours') or 1)));hours.valueChanged.connect(self.update_total);self.grid.setCellWidget(r,1,hours);self.update_total()
 def remove_teacher(self):
  row=self.grid.currentRow()
  if row>=0:self.grid.removeRow(row)
  self.update_total()
 def update_total(self,*args):
  if not hasattr(self,'buttons'):return
  total=0;valid=self.grid.rowCount()>0;parts=[]
  for row in range(self.grid.rowCount()):
   picker=self.grid.cellWidget(row,0);hours=self.grid.cellWidget(row,1)
   if picker is None or hours is None:valid=False;continue
   name=picker.currentText().strip();h=hours.value();total+=h;valid=valid and bool(name) and name in picker.allowed();parts.append(dict(teacher=name,hours=h))
  valid=valid and total==self.wave['hours'];self.parts=parts;self.total.setText(f'시수 합계 {total} / {self.wave["hours"]}'+(' · 적용할 수 있습니다.' if valid else ' · 등록 교사를 선택하고 합계를 맞추세요.'));self.total.setStyleSheet('color:#28634b;' if valid else 'color:#a55032;');self.buttons.button(QDialogButtonBox.Ok).setEnabled(valid);self.add_button.setEnabled(self.grid.rowCount()<min(self.wave['hours'],4 if self.section.get('fixed') else self.wave['hours']))
 def accept(self):
  self.update_total()
  if not self.buttons.button(QDialogButtonBox.Ok).isEnabled():return
  super().accept()

class SimpleWaveDialog(QDialog):
 def __init__(self,owner):
  super().__init__(owner);self.owner=owner;self.specs=section_specs(owner.term,owner.annual.get('sisu_source',{}));self.waves=[];self.selected_grades=set();self.busy=True;self.setWindowTitle('학년별 심플 이동수업 · 가상 편성표 만들기');v=QVBoxLayout(self);bar=QHBoxLayout();bar.addWidget(QLabel('대상 학년'));self.grade=QComboBox();self.grade.addItem('전체 학년',0)
  for g in sorted({s['grade'] for s in self.specs}):self.grade.addItem(f'{g}학년',g)
  current=owner.move_grade_filter.currentData() or (min({s['grade'] for s in self.specs}) if self.specs else 0);self.grade.setCurrentIndex(max(0,self.grade.findData(current)));bar.addWidget(self.grade);self.info=QLabel();self.info.setWordWrap(True);bar.addWidget(self.info,1);v.addLayout(bar);self.tabs=QTabWidget();v.addWidget(self.tabs,1);setup=QWidget();sv=QVBoxLayout(setup);self.tabs.addTab(setup,'1. 분반 수·차수 확인');note=QLabel('선택군별 차수 수를 확인한 뒤 [가상 편성표 만들기]를 누르세요. 만들어진 표에서 차수별 과목 분포를 확인하고 적용합니다.');note.setWordWrap(True);sv.addWidget(note);self.grid=table(['학년','선택군','과목','학점','분반 수','차수 수'],[65,155,200,65,80,80]);self.grid.setRowCount(len(self.specs));sv.addWidget(self.grid,1)
  for r,s in enumerate(self.specs):
   for c,value in enumerate([f'{s["grade"]}학년',s['block'],s['name'],s['hours'],s['sections'],s['periods']]):self.grid.setItem(r,c,item(value,c in (4,5)))
  self.grid.itemChanged.connect(self.edited);self.split=QCheckBox('같은 과목의 분반 수가 차수 수보다 많으면 본반 범위를 나누어 차수 분리');sv.addWidget(self.split);self.split.toggled.connect(self.invalidate);preview=QWidget();pv=QVBoxLayout(preview);self.preview=QTableWidget();pv.addWidget(self.preview,1);self.tabs.addTab(preview,'2. 차수별 가상 편성표');self.message=QLabel('가상 편성표를 만든 뒤 적용하세요.');self.message.setWordWrap(True);v.addWidget(self.message);bar=QHBoxLayout();bar.addWidget(btn('가상 편성표 만들기',self.generate));bar.addStretch();self.buttons=QDialogButtonBox(QDialogButtonBox.Apply|QDialogButtonBox.Cancel);self.buttons.button(QDialogButtonBox.Apply).setText('선택 학년 표 적용');self.buttons.button(QDialogButtonBox.Apply).clicked.connect(self.accept);self.buttons.rejected.connect(self.reject);bar.addWidget(self.buttons);v.addLayout(bar);self.grade.currentIndexChanged.connect(self.grade_changed);self.busy=False;self.grade_changed();self.resize(1080,650)
 def invalidate(self,*args):
  self.waves=[];self.preview.clear();self.preview.setRowCount(0);self.preview.setColumnCount(0);self.tabs.setCurrentIndex(0);self.buttons.button(QDialogButtonBox.Apply).setEnabled(False);self.message.setText('설정이 바뀌었습니다. 가상 편성표를 다시 만드세요.')
 def grade_changed(self,*args):
  grade=self.grade.currentData();selected={grade} if grade else {s['grade'] for s in self.specs}
  for r,s in enumerate(self.specs):self.grid.setRowHidden(r,s['grade'] not in selected)
  needs=any(s['sections']>s['periods'] for s in self.specs if s['grade'] in selected);self.split.setChecked(needs);self.info.setText(f'{self.owner.semester}학기 · '+', '.join(f'{g}학년 {self.owner.term["settings"]["class_counts"][str(g)]}학급' for g in sorted(selected))+(' · 같은 과목 분반이 많아 차수 분리를 선택했습니다.' if needs else ''));self.invalidate()
 def edited(self,cell):
  if self.busy:return
  if cell.column()==5:
   key=tuple(self.specs[cell.row()][x] for x in ('grade','block','hours'));self.busy=True
   for row,s in enumerate(self.specs):
    if tuple(s[x] for x in ('grade','block','hours'))==key:self.grid.item(row,5).setText(cell.text())
   self.busy=False
  self.invalidate()
 def generate(self):
  try:
   grade=self.grade.currentData();selected={grade} if grade else {s['grade'] for s in self.specs};specs=[]
   for r,s in enumerate(self.specs):
    if s['grade'] in selected:
     value=copy.deepcopy(s);value['sections']=integer(self.grid.item(r,4).text(),'분반 수',0,100);value['periods']=integer(self.grid.item(r,5).text(),'차수 수',1,10);specs.append(value)
   self.waves=make_simple(self.owner.term,self.owner.annual['sisu_source'],specs,self.split.isChecked());self.selected_grades=selected
   if not self.waves:raise ValueError('만들 분반이 없습니다. 선택 학년의 분반 수를 확인하세요.')
   populate_wave_matrix(self.preview,self.waves);self.buttons.button(QDialogButtonBox.Apply).setEnabled(True);self.tabs.setCurrentIndex(1);self.message.setText(f'{len(self.waves)}차수 · {sum(len(w["sections"]) for w in self.waves)}분반. 적용 후 각 과목 칸에서 교사를 배정합니다. 다른 학년의 표는 유지합니다.')
  except Exception as error:self.invalidate();self.message.setText(str(error))
 def accept(self):
  if self.waves:super().accept()

class PlanningWindow(WindowsLayoutWindow):
 def __init__(self,test_mode=False):
  self._normal_filter_busy=False;self._move_filter_busy=False;super().__init__(test_mode=test_mode)

 def restore_active(self):
  changed=fill_placeholder_teachers(self.annual);super().restore_active()
  if changed and getattr(self,'_windows_ready',False):self.mark()

 def build_school(self):
  super().build_school();note=QLabel('시수 파일 정원으로 국어1·국어2·수학1처럼 임시 교사명을 만듭니다. 실제 이름으로 바꾸면 담당 수업에도 반영됩니다.');note.setWordWrap(True);self.school_tabs.widget(0).layout().insertWidget(1,note)

 def _filter_bar(self,labels):
  container=QWidget();flow=backend().FlowLayout(container,6);boxes=[]
  for label,minimum in labels:
   group=QWidget();row=QHBoxLayout(group);row.setContentsMargins(0,0,0,0);row.addWidget(QLabel(label));box=QComboBox();box.setMinimumWidth(minimum);box.setMaximumWidth(minimum+70);box.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);box.setMinimumContentsLength(8);row.addWidget(box);flow.addWidget(group);boxes.append(box)
  return container,flow,boxes

 def build_normal(self):
  super().build_normal();container,flow,boxes=self._filter_bar([('학년',105),('교과',135),('과목',190)]);self.normal_grade_filter,self.normal_dept_filter,self.normal_subject_filter=boxes;self.normal_grade_filter.addItem('전체 학년',0)
  for g in (1,2,3):self.normal_grade_filter.addItem(f'{g}학년',g)
  self.normal_dept_filter.addItem('전체 교과','');self.normal_subject_filter.addItem('전체 과목','');flow.addWidget(btn('전체 보기',self.reset_normal_filters));self.normal_filter_count=QLabel();flow.addWidget(self.normal_filter_count);self.pages[2].insertWidget(0,container);self.normal_grade_filter.currentIndexChanged.connect(self.refresh_normal_filters);self.normal_dept_filter.currentIndexChanged.connect(self.refresh_normal_filters);self.normal_subject_filter.currentIndexChanged.connect(self.apply_normal_filter)

 def fill_normal(self):
  super().fill_normal()
  if hasattr(self,'normal_grade_filter'):self.refresh_normal_filters()

 def _combo_values(self,box,values,all_text):
  old=box.currentData();box.blockSignals(True);box.clear();box.addItem(all_text,'')
  for value in sorted(set(values)):box.addItem(str(value),value)
  box.setCurrentIndex(max(0,box.findData(old)));box.blockSignals(False)

 def refresh_normal_filters(self,*args):
  if self._normal_filter_busy:return
  self._normal_filter_busy=True;grade=self.normal_grade_filter.currentData();records=[]
  for sheet,row in self.normal_refs:
   ws=self.legacy.subjects[sheet];records.append((integer(ws.cell(row,1).value,'학년',1,3) if ws.cell(row,1).value else 0,str(ws.cell(row,2).value or ''),str(ws.cell(row,3).value or '')))
  self._combo_values(self.normal_dept_filter,[d for g,d,s in records if not grade or grade==g],'전체 교과');department=self.normal_dept_filter.currentData();self._combo_values(self.normal_subject_filter,[s for g,d,s in records if s and (not grade or grade==g) and (not department or d==department)],'전체 과목');self._normal_filter_busy=False;self.apply_normal_filter()

 def apply_normal_filter(self,*args):
  if self._normal_filter_busy:return
  grade=self.normal_grade_filter.currentData();department=self.normal_dept_filter.currentData();subject=self.normal_subject_filter.currentData();shown=0;self.normal_grid.clearSelection()
  for r,(sheet,row) in enumerate(self.normal_refs):
   ws=self.legacy.subjects[sheet];keep=(not grade or str(ws.cell(row,1).value)==str(grade)) and (not department or str(ws.cell(row,2).value or '')==department) and (not subject or str(ws.cell(row,3).value or '')==subject);self.normal_grid.setRowHidden(r,not keep);shown+=bool(keep)
  self.normal_filter_count.setText(f'표시 {shown} / 전체 {len(self.normal_refs)}행')

 def reset_normal_filters(self):
  self._normal_filter_busy=True
  for box in (self.normal_grade_filter,self.normal_dept_filter,self.normal_subject_filter):box.setCurrentIndex(0)
  self._normal_filter_busy=False;self.refresh_normal_filters()

 def normal_changed(self,cell):
  busy=self.loading;super().normal_changed(cell)
  if not busy and cell.column() in (0,2,3):QTimer.singleShot(0,self.refresh_normal_filters)

 def add_normal(self):
  grade=self.normal_grade_filter.currentData() or 1;subject=self.normal_subject_filter.currentData() or '';course=next((c for c in self.term['courses'] if c['grade']==grade and c['name']==subject),{});bucket=self.normal_dept_filter.currentData() or course.get('bucket','분배 필요');sheet={'국어':'국어','영어':'영어','수학':'수학','사회':'사회','과학':'과학'}.get(bucket.split('(')[0],'교양');self.legacy.subjects[sheet].append([grade,bucket,subject,course.get('hours',1),1,None]+[None]*8);self.fill_normal();self.legacy.edited();self.mark()

 def delete_normal(self):
  selected={i.row() for i in self.normal_grid.selectedIndexes() if not self.normal_grid.isRowHidden(i.row())};by_sheet=defaultdict(list)
  for r in selected:sheet,row=self.normal_refs[r];by_sheet[sheet].append(row)
  for sheet,rows in by_sheet.items():
   for row in sorted(set(rows),reverse=True):self.legacy.subjects[sheet].delete_rows(row)
  self.legacy.undo.clear();self.fill_normal();self.legacy.edited();self.mark()

 def build_moving(self):
  super().build_moving();v=self.pages[3];controls=v.itemAt(2).layout();controls.insertWidget(0,btn('선택 과목 교사·시수 배정',lambda:self.guarded(self.allocate_selected_section)));v.removeWidget(self.move_grid);self.move_grid.hide();v.removeWidget(self.move_more);self.move_more.hide();self.move_tabs=QTabWidget();self.wave_matrix=QTableWidget();self.subject_distribution=QTableWidget();self.move_tabs.addTab(self.wave_matrix,'차수별 이동수업 표 · 교사 배정');self.move_tabs.addTab(self.subject_distribution,'과목별 분반 분포');v.insertWidget(v.count()-1,self.move_tabs,1);self.wave_matrix.cellClicked.connect(self.select_matrix_section);self.wave_matrix.cellDoubleClicked.connect(lambda r,c:self.guarded(lambda:self.allocate_matrix_section(r,c)));container,flow,boxes=self._filter_bar([('학년',110),('차수',225),('과목',180)]);self.move_grade_filter,self.move_wave_filter,self.move_subject_filter=boxes;self.move_grade_filter.addItem('전체 학년',0)
  for g in (1,2,3):self.move_grade_filter.addItem(f'{g}학년',g)
  self.move_wave_filter.addItem('전체 차수','');self.move_subject_filter.addItem('전체 과목','');flow.addWidget(btn('전체 보기',self.reset_move_filters));v.insertWidget(1,container);self.move_grade_filter.currentIndexChanged.connect(self.refresh_move_filters);self.move_wave_filter.currentIndexChanged.connect(self.apply_move_filter);self.move_subject_filter.currentIndexChanged.connect(self.apply_move_filter);note=QLabel('각 행은 한 차수, 각 칸은 그 차수의 교실·과목입니다. 과목 칸을 두 번 누르면 교사 여러 명과 시수를 배분합니다. 교사 2명 이상도 추가 버튼으로 입력합니다.');note.setWordWrap(True);v.insertWidget(v.count()-1,note)

 def fill_moves(self):
  super().fill_moves()
  if hasattr(self,'wave_matrix'):self.refresh_move_filters()

 def refresh_move_filters(self,*args):
  if self._move_filter_busy:return
  self._move_filter_busy=True;grade=self.move_grade_filter.currentData();waves=[w for w in self.term['waves'] if not grade or w['grade']==grade];old=self.move_wave_filter.currentData();self.move_wave_filter.blockSignals(True);self.move_wave_filter.clear();self.move_wave_filter.addItem('전체 차수','')
  for wave in waves:self.move_wave_filter.addItem(wave_caption(wave),wave['id'])
  self.move_wave_filter.setCurrentIndex(max(0,self.move_wave_filter.findData(old)));self.move_wave_filter.blockSignals(False);self._combo_values(self.move_subject_filter,[s['subject'] for w in waves for s in w['sections']],'전체 과목');self._move_filter_busy=False;self.apply_move_filter()

 def apply_move_filter(self,*args):
  if self._move_filter_busy:return
  grade=self.move_grade_filter.currentData();wid=self.move_wave_filter.currentData();subject=self.move_subject_filter.currentData();waves=[w for w in self.term['waves'] if (not grade or w['grade']==grade) and (not wid or wid==w['id']) and (not subject or any(s['subject']==subject for s in w['sections']))];self.visible_waves=waves;indices={w['id']:i for i,w in enumerate(self.term['waves'])};display=[dict(w,_display_codes=[code_letters(indices[w['id']])+code_letters(h) for h in range(w['hours'])]) for w in waves];populate_wave_matrix(self.wave_matrix,display);populate_subject_distribution(self.subject_distribution,display)
  for r,(wave,section) in enumerate(self.move_refs):self.move_grid.setRowHidden(r,wave not in waves)
  summary=[]
  for g in (1,2,3):
   selected=[w for w in waves if w['grade']==g]
   if selected:summary.append(f'{g}학년 {len(selected)}차수 / {sum(len(w["sections"]) for w in selected)}분반')
  self.move_summary.setText(f'{self.semester}학기 · '+(' · '.join(summary) or '선택한 학년·차수의 표가 없습니다.')+f' · 전체 학생 연결 {len(self.term["students"])}명')
  self._resize_wave_rows()

 def reset_move_filters(self):
  self._move_filter_busy=True
  for box in (self.move_grade_filter,self.move_wave_filter,self.move_subject_filter):box.setCurrentIndex(0)
  self._move_filter_busy=False;self.refresh_move_filters()

 def _resize_wave_rows(self):
  if not hasattr(self,'wave_matrix'):return
  for r,wave in enumerate(getattr(self,'visible_waves',[])):self.wave_matrix.setRowHeight(r,min(156,max(86,36+20*max((len(s.get('teachers',[])) for s in wave['sections']),default=1))))

 def _windows_set_font(self,points):
  super()._windows_set_font(points);self._resize_wave_rows()

 def _matrix_ref(self,row,column):
  cell=self.wave_matrix.item(row,column);data=cell.data(Qt.UserRole) if cell else None
  if not data:return None
  return next(((w,s) for w,s in self.move_refs if (w['id'],s['id'])==tuple(data)),None)

 def select_matrix_section(self,row,column):
  ref=self._matrix_ref(row,column)
  if ref:
   index=next(i for i,value in enumerate(self.move_refs) if value[1]['id']==ref[1]['id']);self.move_grid.setCurrentCell(index,3)

 def allocate_matrix_section(self,row,column):
  ref=self._matrix_ref(row,column)
  if ref:self.edit_section_teachers(*ref)

 def allocate_selected_section(self):
  row,column=self.wave_matrix.currentRow(),self.wave_matrix.currentColumn();ref=self._matrix_ref(row,column)
  if ref:self.edit_section_teachers(*ref)
  else:raise ValueError('이동수업 표에서 교사를 배정할 과목 칸을 먼저 선택하세요.')

 def _select_current_flat_row(self):
  ref=self._matrix_ref(self.wave_matrix.currentRow(),self.wave_matrix.currentColumn())
  if not ref:raise ValueError('이동수업 표에서 대상 과목 칸을 먼저 선택하세요.')
  self.move_grid.setCurrentCell(next(i for i,pair in enumerate(self.move_refs) if pair[1]['id']==ref[1]['id']),3)

 def edit_wave(self):
  self._select_current_flat_row();return super().edit_wave()

 def map_move_course(self):
  self._select_current_flat_row();return super().map_move_course()

 def add_extra_for_current(self,moving):
  if moving:self._select_current_flat_row()
  return super().add_extra_for_current(moving)

 def edit_section_teachers(self,wave,section):
  dialog=TeacherAllocationDialog(self,wave,section)
  if dialog.exec():section['teachers']=dialog.parts;self.term['moves_dirty']=True;self.fill_moves();self.mark()

 def swap_sections(self):
  selected=[]
  for cell in self.wave_matrix.selectedItems():
   ref=self._matrix_ref(cell.row(),cell.column())
   if ref and all(ref[1]['id']!=value[1]['id'] for value in selected):selected.append(ref)
  if len(selected)!=2:raise ValueError('이동수업 표에서 맞교환할 과목 칸 두 개를 선택하세요.')
  (a,x),(b,y)=selected
  if a.get('imported') or b.get('imported'):raise ValueError('가져온 표의 구성은 보존합니다. 심플 표의 두 칸만 맞교환할 수 있습니다.')
  if a['grade']!=b['grade'] or a['hours']!=b['hours']:raise ValueError('같은 학년·학점끼리 맞교환하세요.')
  for key in ('subject','bucket','teachers'):x[key],y[key]=y[key],x[key]
  left=self.term['extras'].pop(x['id'],[]);right=self.term['extras'].pop(y['id'],[])
  if right:self.term['extras'][x['id']]=right
  if left:self.term['extras'][y['id']]=left
  self.term['moves_dirty']=True;self.fill_moves();self.mark()

 def simple_dialog(self):
  if not any(c['elective'] for c in self.term['courses']):raise ValueError('시수 파일의 선택과목을 먼저 불러오세요.')
  dialog=SimpleWaveDialog(self)
  if dialog.exec():self.apply_simple_preview(dialog.waves,dialog.selected_grades)

 def apply_simple_preview(self,waves,grades):
  if not waves:return
  if not self.test_mode and any(w['grade'] in grades for w in self.term['waves']):
   if QMessageBox.question(self,'선택 학년 표 바꾸기',', '.join(f'{g}학년' for g in sorted(grades))+'의 이동 표와 교사 배정을 새 표로 바꿉니다. 다른 학년은 유지합니다. 적용할까요?')!=QMessageBox.Yes:return
  remove_imported_grade_homes(self.term,self.legacy.subjects,grades)
  old_ids={s['id'] for w in self.term['waves'] if w['grade'] in grades for s in w['sections']};self.term['waves']=[w for w in self.term['waves'] if w['grade'] not in grades]+waves;self.term['waves'].sort(key=lambda w:w['grade']);self.term['students']=[s for s in self.term['students'] if int(s['grade']) not in grades];self.term['choice_reference']=[s for s in self.term.get('choice_reference',[]) if int(s['grade']) not in grades]
  for sid in old_ids:self.term['extras'].pop(sid,None)
  ensure_choice_metadata(self.term)
  self.term['moves_dirty']=True
  if len(grades)==1:self.move_grade_filter.setCurrentIndex(self.move_grade_filter.findData(next(iter(grades))))
  self.fill_moves();self.move_tabs.setCurrentIndex(0);self.mark();self.status.setText('가상 편성표를 적용했습니다. 각 과목 칸을 두 번 눌러 교사와 시수를 배정하세요.')

 def import_move_path(self,path):
  before={w['id'] for w in self.term['waves']};super().import_move_path(path);grades={w['grade'] for w in self.term['waves'] if w['id'] not in before}
  if len(grades)==1:self.move_grade_filter.setCurrentIndex(self.move_grade_filter.findData(next(iter(grades))))
  self.refresh_move_filters()


EXCEL_TEMPLATE_BYTES='P)h>@6aWAK2mr}aUR_z-O&rPq001Nb000jF004MwFL!TpYhrJ2Yc6<gY>m%NPQx$|1>mb#vnNj45~3(hH{G!12F4jTR&7t@alseh8i)<2gF{sP5#6$TdW)y;4cijDc*DewqJpNXL0~jAxwuzw%=V#!?KqVFozmfz=pah)k^7=x&UxvjWHV#XT+xED1aBz?ow=g4m%Jp@6VHe_c)6<URtD`NocAs*|0NN1Kn1^_A3tB;ATHhWq@V$jdN(O}>GayJx>lRV^=8vNwQ!T9|47JMXK+X67%=85C85{ZQRLYz3_^~BytCx}@puAIO9KQH000080LfBbUB_wUqR9aO0QLs}01W^D0C;RKb98xZWpgfgZEVF=OK;;K5dJHO`^JyvQAMRyA41woFYTdMY-0y$01HUv^w+Np#CE!yZrbiDzWAFF-$RVXzPjlopjU3J(2C$}mSV(JsVkuxg14^zafxrPue!B$JK#?n&K>F`D7)?m-Z<B;lf;%AE}5O_ma9%et&L>P&a`O~+ZxU)+tVZ@d73U0$%MkaVy%_4sMK5K2wn^=Z}x^>84#Rh7$to}G08*go*58M`+hPqPGH^|!QdFL2&V`7BGO9@+91;u1XG&N=eNuBbHcv`I#66Jm#bC&y{LZ_4$mpV5m;{_0EUsw!$<@`|8ALc+$bslP{hx>mJ_VB;)7y5{8v(A*e=T#pXON&q6)d1`y-=C4*35_pHh1H@bIyI1pX!qZ7ObtyUg&|>=E$Vh1nR<Y$9~J4WQ7@X&G=OSfdq#=)9L0pm!@dz*E1VFZDaiu10DrsdPUpf>Vt8QSYGuh%iXSA{b32_ZAcN)mPQKdbBw%kewjF+7@<?TUl^J{U^uMe3xo9tpvbW-FY!ze;6S@e}s$kN0<yEKU0MH`6Fawgp2<gAuirz=ll-7Tk4^Y`Y$`dkG&rp?$&gLtuMzv`1LPPO9KQH000080LfBbUHV)BSpx$A0NM=z022TJ0C;RKbZBL5WiNDSWo>0KE_iKhy;s|En=lmo6-Mt3H*@oZWD>`2AJS>3$q&dNK#dR{NsgVr?;vghjN>$R><3F?&)G%iu)^23`<!U6h;dxd5SUj6&=8G^7}GQaTakS8!R^g8oQn+QNTV=EAy{NkeE<Cnw0%w}pTiJjLTu)`&Z7+FkY5!WME5yK3YJ5`uL_pxF@rly)12s*VYqq@F$HbjB|$l&f|m;sVNcNkvhrH|VwOMrjV}n(ULgs=4%4{UJ)^w<8i8Ca2n&HBKS0xOuJtyGh>2h&a3w!YU>y;^STc~M>o(F@TK>%J7$ky-F>vXZ-!7v>z$ikrmZO4A$2EMb0V}9#cp!V=nf4$+VX(&xfqQSw`T-JE4QJyUT?NYrryn3u)zBFQ+!@w=VD|$gsv5eZfZ6iSvzGk;iOLA3FJrjt`M%r0TTD`r9|!S)>l)regYRIv(rQ%#Dte9gD@kyKWZ&iRZ^2dt6|%}uV5*6?4N72CHYg-`&9L@}(@aPnI7jduK*Wy%^Z{p%>AM1sP#+;}={g2o-3+-kxtM$;6HLgHcq8bMOL4p)I9_2w<U~fbrPyQ(!WzOJFlDeC^Ey?^wN1f8V1UV7(m^m4)tc)yPd%KIZT_=}>!vqbJAiWzMR&n)6rX4r<SgZ?h7xzO4$q#@(a{Zc*eB|ccXF~2-~6zU;HVH?DG$L^gXJmV%xb&k5hN%s3sxuSmGvwo4rWt#WPNsPPbe|ZV2ql)#*~t&X6w4}3`JI?c>ZA}K`<et+^S0ySs&X0q5YY*EBU?V?*7XxHjIl0$g>J3FSX|@RcHdk`2rfN+?mVK=)*lkNrECVvC>T+xu~-oy!=^oIVrXRv8OEFX=}1&e_$K}$1@!RXffuZDS#GZ*0s<0{i0ikWRt<#$$JlNg_q-&QxPlW45jzywc>TUI?HkOe$>FVrtH?6eiAQmJ_gFUr1(eRf7DYet33Cysp?SWO&YB|A<w>$(RN+=b%r`@+0tX1*D*O8{DEp#ZvFvKO9KQH000080LfBbT@4<&=w$!^0CNBU02BZK0C;RKb7*05Wn@!ya%pa7b1ryoYz4tl3d0}_0MM&Q{%71i#*o^cMcT9qCKi(okH7bpZE|xz8d|#~c=`a2Wba3nE5X;!#|O4`nNii;<R%(tf?{?@MBNK<R^M-u$?fcev#IanLcIs&Lkp2{!&eAz<Xi<Du76NV0|XQR000O8$x>cjax2U>Km-5)f)@Y)7ytkOcx*3sZ*psMXk}$|b1!pfWo2|RE_iKho!Cup;zk$;@UJqOdjpv8k|@rq@%y{AmD;lxhF~qWkv$veo>ppBs<fA;>bsJ(hwZJEwwEgXN{jOyDjQ6o{6&#ZnfckzWAmSh1wMN=k0#`brCFH7B5fTtDPi#-8HVwtNMG^MCw=<t{A_+YOVXFwm@!V~(In1J=OP_*K0R$TvcZ@|L3Wf(Sv-#>qa=+2o*gCWWh0xWEEtw$(WD_Xo83kfgfT4|mil?fX4%$^WaDI}rQy&HW0r}uNl9_(7fJH6IBX0HDk`Qy%*gz+=_KSLZBg>&YIsZuPo_2-afwYPBE9HP5)62F#rz;<B7Ko?o<z^X%Q2@U;{j(P9i_=@7E{tVKWl8<%l7Q)KGpIg`Y9Q*QSfTQpC>b&6%9q&>XcpPr-Nit77UUJiNYdUN}^z1{+)$GJ{D=KPsunO4q04&%)zUSC(#$HV^3|C<-)35s8`-zmAC7aAFs-f>y>v_<(+!v-Bo$FUU_d--m6#MUzPXkm7lE2PwJJon$^B()@-oecr|xktJ-?SpjLxw^A&?y4XW)|3~Du~HefNR)u7sf#o*uuji<*z`P`5L9u$)_nUS<Osk}xp{Io?$R{nEyk!CzCk6fMS?`}VSxPH93CHei^#c#ip{D+(T-Cfc6YT16>;bPfgedmQqz+_+wFcp{vOb2EFGl5yaY+w#B7nldk-?T=V{l*dq8%rRRC$|5y1dF#1i~Be0{Qr5#@2*LHf0JMT_4xfQS$zAReEjfpe)onve)VVm<2U*BEm{2i_2Sn*@}J)4*AMwG-yOmA62N)^lYuF~RA3q~9hd>k1ZDxVfjPijU>-1E*tcHojrD5p7GD69fXToVU@9;Tm=4SUW&*Q-*}xoNE-(+6-`*GMF(t)Um$pzn#MWPCHqt&WJ9M_v1||WMfhoXLU>YzTm;uZLW&yK-Ilx?C9x#8?cGB)F(-!*s((aTUx?5=jlYq&<6ksYa4VVth0A>QSfZ4ztU@kBZn7?T|X?G7vy9?3=CIORyDZo@<8ZaH00n7wu0keTQz+7M+Fu%Jm?cO12_dwdfBw#Wy1(*s<1EvErfSJH7U^XxZm<!AU=J)oc-9IGlK1dsw1WX2|08@c!z;s{+FcX*s%m(HFbAfrl{QkbQPYy}@1f&g20wx1ffT_SVU^*}Zm<h}RW&?A8xxhSN{>i?yi(k9{A9r!qPTmM5gfc<}p^8vLs3SBGng}g~HbMuXi_k;pZ{cqIt%Krkq4)tx2xWu{LKUHgP)BGWG!a?|ZG;X&7omsH-@@Jag@fW3Q2YQTgfc<}p^8vLs3SBGng}g~HbMuXi_k;pZ($XG^|H5mO*0KHnG>X!VVsc(8*z~~k9w4(%atg{JeiiG4kgR?%GGSlf+0(bS(}nklJNCpdBOGT^z(lKP)h>@6aWAK007BSUR^KZtI8+=001Zf000XB003WdWo&aVE^=jTbML#qJU@7CY#?@Ja&u{KZapF~E-)e>Wo~0{WNB_^JtB2<W-T}(KR!HCWo%(|X>V?GXlZbBAb4$TZgV{%XmoUNIxjDCV`yb<VRJ5TaAj_IZER+5a&2LBb1rXkXD@JJV{2h&WiK)?Fg7o8Wo%(|X>V?GXlZbBB0fA)Wo%(|X>V?GXlZaDRC#b^JtAmybZ|N^FLPsPWo=<|E^lyUZg_2MW^ZzBVRUmYZ*pfZZ)Rp`V`W5dV|8t1Zgej)FfcYRa%F5`bZKvHb7*OBb1!dZW@%$(L~mntZDnqBA|O;@a%W|9Jt8l7Y%h0ja%*C5Z)+}iZEPYSNn|}DQZQv=I5lK9V`DO9VKg%`Vj>_fK0Gf{Wo%(|X>V?GXlZbBK2S>o1QY-O00;odQeIt*Dy~fs0RRB<0ssIS0001ZY%gDOWo&aVcW-iQVsCG2E_iKhE^=jTbG4F7PQx$|hOc6IPn?IF2Wr|48@8nvm^$M)svnW<LV7k99EmF+3PK5D!6uto{3Ct(=GVNxzHRrD(c~F@7@TcsmZX%R6|Ng>-_lEzcQxJbwg=P@2WNvC#y}>cZD^^AalB_N2!#eh;zqQS(b9PXF(l6SYy@$J9$B8ICG&FzT{6k>I^utbPRc>xgA*5nHvR!-Azn2GN{--rj4fr8{?3xgXi6TtmL5_rx~!8W<fY&oGD_HLLQ$c?rOz$;n%T@sAU3(IP7;cabL4AU1qB|vr|1XU|88r(n(5VPBe4L{RGSlrX4TSOoIeMJ7?)~4@#g`Eao%1Hh0N;`#HQdptIC@mTYT>B15ir?1QY-O00;odQeIt+g4wAS0RR9~0{{RM00016LvL<$Wo~p|RC#b^b6qZYZEUTRK~BRk5Jj&Nd5dbNED%CTy8yO;1Q)QJNn+I=Tb^l1&&GlyaRpQdMSzeZ)NVYR@q7O-=Hu<X+K%2810=EmYq6H4C;&}pEOxcnbGy10+fDUyh(N{Y9a1fN=6ItNnI60*86x25T^o|uOfsZSMQwJv19e%JSIPurKwj~YAvV<=w0iHjxE~pC(vIGV;&$3Qs%oKQbk=CL0o8!bFUcyjtu@dDv-f~3DJIYj^#JUh%u{-8@gjrOpUwo1{wMuvB@?*3L%oeOD;@_($u>|t>BJA(LoL+k6!F0U$ul?1&?PnZ;9+{#CkM!w#j?Fl&^&Xp*qy!eclJ_{*N}GkBdI)2@BcH*%%6j(d?K4qP)h*<6ay3h000O8$x>cjS=>z=$^ZZWBmn>b4*&oF0000000000q=5hc004MwFL!TpYhrJ2Yc6<gY*0%90u%!j000080LfBbUB_wUqR9aO0QLs}01W^D00000000000HlHU0001ZY%g<kd2D5KE_iKhP)h*<6ay3h000O8$x>cj`dk570|Nj6+6@2z6951J0000000000q=D-K004MwFLY>SZDlWXXk~3>F)ny*Y*0%90u%!j000080LfBbT@4<&=w$!^0CNBU02BZK00000000000HlE*1^@tfY%g<YVRB_;Q*?4^ZfA2Ycx`M@O928D0~7!N00;odQeIthE6g@P1ONbn7XSbl00000000000001_fwl$!0C;RKcW-iQb7*B{baO9rXk}$|F)ny*Y*0%90u%!j000000LfBbT`%IR$|wN<04M<f01E&B00000000000HlE|3jhFLa%F6DFD`OrY;#ac0Rj{Q6aWAK2mr}aUR{hTu1ydD008m=000^Q0000000000005+ceGC8qcx*3Ua%F6DFL!TpYhrJ2Yc6<gY%X$TY;#ac0Rj{Q6aWAK2mr}aUR{lX*{K!*002`1000vJ0000000000005+c#SH)eTSISdbY*UIUsQQ;WpiCFcx`M@O9ci10000800;mB0ssIE4*&oF00'

# Windows의 각 입력 단계에서 현재 내용을 담은 엑셀을 작성·검사·적용한다.
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.workbook.defined_name import DefinedName
from io import BytesIO
import shutil

EXCEL_LABELS={'start':'시작 정보','roster':'교사 명단·학기 연결','school':'학교·학급·교시','normal':'반별 과목·교사 배정','moving':'차수별 이동수업 교사 배정','simple':'분반 수 초안 분반·차수','choices':'학생 선택 내역','conditions':'고정·금지 편성 조건','fixed':'고정 배치표'}
EXCEL_HEADERS={
 '학교':['학교 이름','학년도','1학년 학급 수','2학년 학급 수','3학년 학급 수'],
 '학교정보':['학교 이름','학년도'],
 '교과정원':['교과','1학기 교사 수','2학기 교사 수'],
 '개설과목':['학기','학년','교과','과목','학점','개설방식','선택군','분반 수','선택 인원'],
 '선택군':['학기','학년','선택군','합계 학점'],
 '교사명단':['교사번호','학기','교과','교사 이름','권장 시수','육아시간','육아 요일','연결 교사번호','비고'],
 '학급교시':['학기','학년','학급 수','월','화','수','목','금','창체'],
 '학교설정':['학기','점심 전 마지막 교시','체육 동시 최대','육아 마지막 교시 기준','수업 없는 칸 이름','학기간 반영 강도'],
 '반별과목':['수업번호','학년','반','과목','교과','학점']+[value for n in range(1,5) for value in (f'교사{n}',f'시수{n}')],
 '분반차수':['학년','선택군','과목','학점','분반 수','차수 수','차수 분리 허용'],
 '학생선택':['학년','진급 전 학번','이름','선택과목(쉼표)'],
 '편성조건':['학년','반','요일','교시','처리','과목','교사'],
}

def excel_text(value):return str(value if value is not None else '').strip()

_excel_original_section_specs=section_specs
def section_specs(term,source):
 specs=_excel_original_section_specs(term,source)
 for spec in specs:
  key=json.dumps([spec['grade'],spec['block'],spec['hours']],ensure_ascii=False)
  if key in term.get('simple_periods',{}):spec['periods']=term['simple_periods'][key]
 return specs

def remember_simple_specs(term,specs):
 lookup={(s['grade'],s['block'],s['name'],s['hours']):s for s in specs}
 for c in term['courses']:
  key=(c['grade'],c['block'],c['name'],c['hours'])
  if c['elective'] and key in lookup:c['sections']=lookup[key]['sections']
 for spec in specs:term.setdefault('simple_periods',{})[json.dumps([spec['grade'],spec['block'],spec['hours']],ensure_ascii=False)]=spec['periods']

def excel_int(value,label,lo,hi):return integer(value,label,lo,hi)

def excel_new_book():
 book=load_workbook(BytesIO(base64.b85decode(EXCEL_TEMPLATE_BYTES)));book._excel_lists={};return book

def excel_sheet(book,name,rows,note='',headers=None):
 sheet=book.copy_worksheet(book['입력']);sheet.title=name;headers=headers or EXCEL_HEADERS[name];sheet['A1']=name;sheet['A2']=note;sheet.freeze_panes='B5';sheet.sheet_view.showGridLines=False;sheet.delete_rows(4,max(1,sheet.max_row-3))
 for column,value in enumerate(headers,1):
  cell=sheet.cell(4,column,value);cell.font=Font(name='맑은 고딕',size=11,bold=True,color='FFFFFF');cell.fill=PatternFill('solid',fgColor='244A60');cell.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True);sheet.column_dimensions[get_column_letter(column)].width=18 if '시수' not in value else 10
 sheet.row_dimensions[4].height=32
 for r,values in enumerate(rows,5):
  sheet.row_dimensions[r].height=28
  for c,value in enumerate(values,1):
   cell=sheet.cell(r,c,value if value is not None else '');cell.font=Font(name='맑은 고딕',size=11,color='1F2937');cell.fill=PatternFill('solid',fgColor='FFF8DD');cell.alignment=Alignment(horizontal='left' if isinstance(value,str) else 'right',vertical='center',wrap_text=False)
   if isinstance(value,str):cell.data_type='s'
 for c,h in enumerate(headers,1):
  if any(k in h for k in ('과목','선택군','육아','연결','창체','처리','학년도','학교 이름')):sheet.column_dimensions[get_column_letter(c)].width=25
  if h in ('학기','학년','반','학점','교시','월','화','수','목','금'):sheet.column_dimensions[get_column_letter(c)].width=9
  if h in ('권장 시수','분반 수','차수 수','학년도'):sheet.column_dimensions[get_column_letter(c)].width=13
  if h in ('교사번호','수업번호'):sheet.column_dimensions[get_column_letter(c)].width=14
  if h in ('학기','학년','반','학점','교시','월','화','수','목','금','분반 수','차수 수','권장 시수','합계 학점') or h.startswith('시수'):
   for r in range(5,sheet.max_row+1):sheet.cell(r,c).alignment=Alignment(horizontal='center',vertical='center')
  if h in ('선택과목(쉼표)','수업 없는 칸 이름'):sheet.column_dimensions[get_column_letter(c)].width=64
  if '학번' in h:
   for r in range(5,max(6,sheet.max_row+1)):sheet.cell(r,c).number_format='@'
 sheet.auto_filter.ref=f'A4:{get_column_letter(len(headers))}{max(5,sheet.max_row)}';return sheet

def excel_list(book,sheet,cell_range,values):
 values=tuple(dict.fromkeys(excel_text(x) for x in values if excel_text(x)))
 if not values:return
 if '선택목록' not in book:book.create_sheet('선택목록').sheet_state='veryHidden'
 store=book['선택목록'];cache=book._excel_lists
 if values not in cache:
  col=len(cache)+1;cache[values]=col
  for r,value in enumerate(values,1):store.cell(r,col,value)
 col=cache[values];letter=get_column_letter(col);name='ManduList'+str(col)
 if name not in book.defined_names:book.defined_names.add(DefinedName(name,attr_text=f"'선택목록'!${letter}$1:${letter}${len(values)}"))
 dv=DataValidation(type='list',formula1=name,allow_blank=True);dv.errorTitle='입력 값 확인';dv.error='목록의 값을 선택하세요. 교사는 학교·교사 탭에서 등록합니다.';dv.showErrorMessage=True;dv.errorStyle='stop';sheet.add_data_validation(dv);dv.add(cell_range)

def excel_records(book,name):
 if name not in book:raise ValueError(f'{name} 시트가 없습니다. 해당 탭에서 받은 양식을 사용하세요.')
 sheet=book[name];heads={excel_text(c.value):c.column for c in sheet[4] if c.value};missing=[h for h in EXCEL_HEADERS[name] if h not in heads]
 if missing:raise ValueError(name+' 4행에 없는 열: '+', '.join(missing))
 for r in range(5,sheet.max_row+1):
  values={key:sheet.cell(r,col).value for key,col in heads.items()}
  if not any(v not in (None,'') for v in values.values()):continue
  for key,col in heads.items():
   if sheet.cell(r,col).data_type=='f':raise ValueError(f'{name}!{get_column_letter(col)}{r}: 수식은 값으로 붙여넣은 뒤 불러오세요.')
  yield r,values

def excel_parts(record,h,roster,allowed,count=4):
 parts=[]
 for n in range(1,count+1):
  name=excel_text(record.get(f'교사{n}'));value=record.get(f'시수{n}')
  if name or value not in (None,''):
   assert_registered(name,roster)
   if not name or name not in allowed:raise ValueError(f'교사{n}: 해당 교과에서 허용한 등록 교사를 선택하세요. 다른 교과는 프로그램에서 먼저 추가하세요.')
   parts.append(dict(teacher=name,hours=excel_int(value,f'시수{n}',1,h)))
 if parts and sum(p['hours'] for p in parts)!=h:raise ValueError(f'교사별 시수 합계가 {h}여야 합니다.')
 # 입력한 회차 순서를 보존합니다.
 return parts

def excel_structure(wave):
 return dict(id=wave['id'],grade=wave['grade'],label=wave['label'],hours=wave['hours'],participants=wave['participants'],sections=[{k:s.get(k) for k in ('id','subject','bucket','room','fixed','allowed')} for s in wave['sections']])

def build_input_excel(owner,kind):
 E=backend();annual=owner.annual;term=owner.term;book=excel_new_book();meta=dict(schema=1,kind=kind,semester=owner.semester,school=annual['school'],year=annual['year']);departments=list(dict.fromkeys([t['bucket'] for t in term['roster']]+['국어','수학','영어','사회(공통)','과학(공통)','체육','음악','미술','분배 필요']))
 if kind=='start':
  excel_sheet(book,'학교',[[annual['school'],annual['year']]+[term['settings']['class_counts'][str(g)] for g in (1,2,3)]],'학교 이름·학년도를 입력하세요. 시작 정보의 학급 수는 두 학기에 공통 적용합니다.')
 if kind=='school':excel_sheet(book,'학교정보',[[annual['school'],annual['year']]],'학기별 학급 수·교시는 학급교시 시트에서 입력합니다.')
 if kind=='start':
  counts={sem:Counter(t['bucket'] for t in a['roster']) for sem,a in annual['terms'].items()};excel_sheet(book,'교과정원',[[d,counts['1'][d],counts['2'][d]] for d in sorted(set(departments)|set(counts['2']))],'정규·기간제를 합한 총 교사 수를 입력합니다. 이름은 교과별로 자동 생성됩니다.')
  calculated={(int(sem),s['grade'],s['name']):s['sections'] for sem,a in annual['terms'].items() for s in section_specs(a,annual.get('sisu_source',{}))};rows=[[c['semester'],c['grade'],c['bucket'],c['name'],c['hours'],c['mode'],c['block'],calculated.get((c['semester'],c['grade'],c['name'])) if c['elective'] else c.get('sections'),c.get('demand')] for a in annual['terms'].values() for c in a['courses']];s=excel_sheet(book,'개설과목',rows,'선택과목은 개설방식=선택인원, 선택군·분반 수를 입력합니다. 기존 연간 입력은 시작 정보를 적용하면 교체됩니다.');excel_list(book,s,'F5:F2000',['학급수','학급수/2(올림)','학급수/2(내림)','선택인원']);excel_list(book,s,'C5:C2000',departments)
  excel_sheet(book,'선택군',[[b['sem'],b['grade'],b['block'],b['credits']] for b in annual.get('sisu_source',{}).get('blocks',[])],'합계 학점 예: 3학점 과목을 3개 차수 수강하면 9학점.')
 elif kind=='roster':
  refs={f'T{sem}-{i+1:03d}':dict(semester=sem,id=t['id'],name=t['name']) for sem,a in annual['terms'].items() for i,t in enumerate(a['roster'])};codes={v['id']:key for key,v in refs.items()};rows=[]
  for sem,a in annual['terms'].items():
   for t in a['roster']:rows.append([codes[t['id']],int(sem),t['bucket'],t['name'],t.get('target',19),t.get('childcare','없음'),t.get('childcare_days',''),codes.get(t.get('link'),''),t.get('note','')])
  meta['teachers']=refs;s=excel_sheet(book,'교사명단',rows,'교사번호는 유지하세요. 새 교사는 번호를 비우고 추가합니다. 누락 행은 유지하며 삭제는 프로그램에서 합니다. 연결은 반대 학기 교사번호입니다.');excel_list(book,s,'F5:F1000',E.CHILDCARE_TYPES);excel_list(book,s,'C5:C1000',departments)
 elif kind=='school':
  excel_sheet(book,'학급교시',[[int(sem),g,a['settings']['class_counts'][str(g)]]+[a['grade_periods'][str(g)][d] for d in DAYS]+[','.join(a['settings']['activities'][str(g)])] for sem,a in annual['terms'].items() for g in (1,2,3)],'학기·학년은 유지하세요. 창체 예: 월1,수5,수6. 각 요일의 숫자는 마지막 교시입니다.')
  s=excel_sheet(book,'학교설정',[[int(sem),a['settings']['lunch_after'],a['settings']['pe_max'],a['settings']['childcare_last'],','.join(a['settings']['block_labels']),annual.get('history_weight',1)] for sem,a in annual['terms'].items()],'학기별 점심·체육·육아 기준입니다. 학기간 반영 강도는 0~3이며 두 행의 값을 같게 입력합니다.');excel_list(book,s,'D5:D6',E.CHILDCARE_LAST_OPTIONS)
 elif kind=='normal':
  refs={};rows=[]
  for r,(name,n) in enumerate(owner.normal_refs):
   if owner.normal_grid.isRowHidden(r):continue
   ws=owner.legacy.subjects[name];code=f'N{r+1:04d}';refs[code]=owner.normal_key(name,n);values=[code,ws.cell(n,1).value,ws.cell(n,5).value,ws.cell(n,3).value,ws.cell(n,2).value,ws.cell(n,4).value]+[ws.cell(n,c).value for c in range(7,15)];rows.append(values)
  meta['lessons']=refs;s=excel_sheet(book,'반별과목',rows,'현재 필터의 행을 담았습니다. 수업번호는 유지하고 교사·시수를 입력하세요. 새 수업은 번호를 비웁니다. 누락 행은 지우지 않습니다.')
  for r,values in enumerate(rows,5):
   names=teachers_for(values[3],values[4],term['roster'],term['extras'].get(refs[values[0]],[]))
   for col in ('G','I','K','M'):excel_list(book,s,f'{col}{r}',names)
 elif kind=='moving':
  waves=getattr(owner,'visible_waves',term['waves'])
  if not waves:raise ValueError('이동수업 표를 가져오거나 분반 수 초안로 가상 표를 먼저 만드세요.')
  rooms=sorted({s['room'] for w in waves for s in w['sections']});headers=['학년','차수','참여 반','학점','입력 구분']+[f'{c}실' for c in rooms];rows=[];meta['matrix']=[];meta['structures']=[excel_structure(w) for w in waves]
  for wave in waves:
   row=5+len(rows);byroom={s['room']:s for s in wave['sections']};label=re.sub(r'^'+str(wave['grade'])+r'학년\s*','',wave['label']);label=re.sub(r'\s*·\s*\d+학점$','',label);prefix=[wave['grade'],label,','.join(map(str,wave['participants'])),wave['hours']];rows.append(prefix+['과목']+[byroom[c]['subject'] if c in byroom else '' for c in rooms])
   for n in range(wave['hours']):
    for field in ('teacher','hours'):rows.append(prefix+[(f'교사{n+1}' if field=='teacher' else f'시수{n+1}')]+[(byroom[c].get('teachers',[])[n].get(field,'') if n<len(byroom[c].get('teachers',[])) else '') if c in byroom else '' for c in rooms])
   for col,room in enumerate(rooms,6):
    if room in byroom:meta['matrix'].append(dict(wave=wave['id'],section=byroom[room]['id'],row=row,column=col))
  meta['matrix_headers']=headers;meta['matrix_layout']=[row[:5] for row in rows];s=excel_sheet(book,'이동수업표',rows,'차수별 과목 표에서 교사·시수 줄의 노란 칸만 작성하세요. 3학점은 2+1 등으로 배분합니다. 과목·교실·참여 반·행 배치는 유지합니다.',headers)
  for c in range(6,len(headers)+1):s.column_dimensions[get_column_letter(c)].width=23
  for col,width in zip('ABCDE',(8,36,15,8,14)):s.column_dimensions[col].width=width
  s.freeze_panes='F5';s.auto_filter.ref=None
  for loc in meta['matrix']:
   w=next(w for w in waves if w['id']==loc['wave']);sec=next(x for x in w['sections'] if x['id']==loc['section']);r,c=loc['row'],loc['column'];s.cell(r,c).fill=PatternFill('solid',fgColor=course_color(sec['bucket']).lstrip('#'));s.cell(r,c).font=Font(name='맑은 고딕',size=11,bold=True);names=teachers_for(sec['subject'],sec['bucket'],term['roster'],term['extras'].get(sec['id'],[]))
   for n in range(w['hours']):excel_list(book,s,f'{get_column_letter(c)}{r+1+2*n}',names)
  for r in range(5,s.max_row+1):
   for c in range(1,6):s.cell(r,c).fill=PatternFill('solid',fgColor='EBF0F4')
   for c in (1,3,4):s.cell(r,c).alignment=Alignment(horizontal='center',vertical='center')
   if s.cell(r,5).value!='과목':
    for c in range(1,5):s.cell(r,c).font=Font(name='맑은 고딕',size=11,color='73818D')
 elif kind=='simple':
  specs=section_specs(term,annual.get('sisu_source',{}));grade=owner.move_grade_filter.currentData() or 0;specs=[s for s in specs if not grade or s['grade']==grade];s=excel_sheet(book,'분반차수',[[x['grade'],x['block'],x['name'],x['hours'],x['sections'],x['periods'],'예' if x['sections']>x['periods'] else '아니오'] for x in specs],'분반 수·차수 수를 수정하면 이 학년의 가상 표를 새로 만듭니다. 같은 선택군·학점의 차수 수는 같게 입력하세요.');excel_list(book,s,'G5:G1000',['예','아니오'])
 elif kind=='choices':
  refs=term.get('choice_reference') or term['students'];excel_sheet(book,'학생선택',[[s['grade'],s['previous_id'],s['name'],', '.join(s.get('selections',{}).get(str(owner.semester),[]))] for s in refs],'현재 학기의 선택 내역입니다. 학생 개인 시간표에는 별도로 진급 학번·분반 배정이 포함된 이동수업 파일이 필요합니다.')
 elif kind=='conditions':
  rows=[];ws=owner.legacy.table['Sheet1'];names={t['name'] for t in term['roster']};known={c['name'] for c in term['courses']}|{excel_text(row[2]) for sh in E.subject_sheet_names(owner.legacy.subjects) for row in owner.legacy.subjects[sh].iter_rows(min_row=2,values_only=True) if row[2]}
  for row in ws.iter_rows(min_row=2):
   key=E.class_key(row[0].value)
   if not key or key[1]>term['settings']['class_counts'][str(key[0])]:continue
   for cell in row[1:]:
    sl=E.slot_key(ws.cell(1,cell.column).value);text=excel_text(cell.value)
    if not sl or not text or sl[1]>term['grade_periods'][str(key[0])][sl[0]]:continue
    bans=E.split_table_teacher_names(text);subject,teacher=E.parse_fixed_subject(text,known)
    if bans and set(bans)<=names:rows.append([*key,*sl,'교사금지','',','.join(bans)])
    elif subject:rows.append([*key,*sl,'수업고정',subject,teacher or ''])
    elif text=='수업없음':rows.append([*key,*sl,'수업없음','',''])
  s=excel_sheet(book,'편성조건',rows,'반=전체는 해당 학년 전체 반에 적용합니다. 비우기는 일반 고정·교사금지를 해제합니다. 이동 차수·창체는 고정배치표에서 수정하세요.');excel_list(book,s,'C5:C3000',DAYS);excel_list(book,s,'E5:E3000',['교사금지','수업고정','수업없음','비우기']);excel_list(book,s,'G5:G3000',[t['name'] for t in term['roster']])
 else:raise ValueError('지원하지 않는 입력 양식입니다.')
 book.remove(book['입력']);write_json_sheet(book,'양식정보',meta);book.active=0;return book

def read_input_excel(owner,path,kind):
 book=load_workbook(path,data_only=False)
 try:
  meta=read_json_sheet(book,'양식정보',{})
  if meta.get('schema')!=1 or meta.get('kind')!=kind:raise ValueError('해당 입력 탭에서 받은 엑셀 양식인지 확인하세요.')
  if kind not in ('start','roster','school') and meta.get('semester')!=owner.semester:raise ValueError(f'{meta.get("semester")}학기 양식입니다. 오른쪽 위 작업 학기를 바꾸세요.')
  if kind!='start' and (meta.get('school')!=owner.annual['school'] or meta.get('year')!=owner.annual['year']):raise ValueError('양식의 학교·학년도가 현재 작업과 다릅니다. 현재 탭에서 양식을 다시 받으세요.')
  annual=copy.deepcopy(owner.annual);term=annual['terms'][str(owner.semester)];E=backend();a,b=decode_books(term);messages=[];preview=[]
  if kind=='start':
   school=list(excel_records(book,'학교'))
   if len(school)!=1:raise ValueError('학교 시트에는 학교 정보 한 행이 필요합니다.')
   values=school[0][1];name=excel_text(values['학교 이름'])
   if not name:raise ValueError('학교!A5: 학교 이름을 입력하세요.')
   raw=dict(app='정원·시수 계산기',settings=dict(school_name=name,year=excel_int(values['학년도'],'학년도',2000,2200),classes_now={str(g):excel_int(values[f'{g}학년 학급 수'],f'{g}학년 학급 수',1,16) for g in (1,2,3)}),teachers={},teachers_s={'1':{},'2':{}},temps={},temps_s={},rows=[],blocks=[])
   seen=set()
   for r,v in excel_records(book,'교과정원'):
    department=excel_text(v['교과'])
    if not department or department in seen:raise ValueError(f'교과정원 {r}행: 교과가 없거나 중복됩니다.')
    seen.add(department)
    for sem in ('1','2'):raw['teachers_s'][sem][department]=excel_int(v[f'{sem}학기 교사 수'] if v[f'{sem}학기 교사 수'] not in (None,'') else 0,f'교과정원 {r}행 {sem}학기',0,100)
   # .sisu는 연평균 교사 합계와 학기별 기간제 수를 합쳐 정원을 계산한다.
   raw['teachers']={d:(raw['teachers_s']['1'][d]+raw['teachers_s']['2'][d])/2 for d in seen};raw['temps_s']={d:[max(0,raw['teachers_s']['1'][d]-raw['teachers_s']['2'][d]),max(0,raw['teachers_s']['2'][d]-raw['teachers_s']['1'][d])] for d in seen}
   for r,v in excel_records(book,'개설과목'):
    try:
     sem=excel_int(v['학기'],'학기',1,2);g=excel_int(v['학년'],'학년',1,3);h=excel_int(v['학점'],'학점',1,12);subject=excel_text(v['과목']);dep=excel_text(v['교과']);mode=excel_text(v['개설방식']) or '학급수';block=excel_text(v['선택군'])
     if not subject or not dep or mode not in ('학급수','학급수/2(올림)','학급수/2(내림)','선택인원'):raise ValueError('과목·교과·개설방식을 확인하세요.')
     if mode=='선택인원' and (not block or h>5):raise ValueError('선택과목은 선택군과 1~5학점이 필요합니다.')
     raw['rows'].append(dict(id=uid(),sem=sem,grade=g,name=subject,dept=dep,credits=h,mode=mode,block=block,include=True,actual=excel_int(v['분반 수'],'분반 수',0,100) if mode=='선택인원' else None,students=excel_int(v['선택 인원'] or 0,'선택 인원',0,10000)))
    except ValueError as error:raise ValueError(f'개설과목 {r}행: {error}') from error
   block_keys=set()
   for r,v in excel_records(book,'선택군'):
    sem=excel_int(v['학기'],'학기',1,2);g=excel_int(v['학년'],'학년',1,3);name=excel_text(v['선택군']);key=(sem,g,name)
    if not name or key in block_keys:raise ValueError(f'선택군 {r}행: 선택군이 없거나 중복됩니다.')
    block_keys.add(key);raw['blocks'].append(dict(sem=sem,grade=g,block=name,credits=excel_int(v['합계 학점'],'합계 학점',1,40)))
   if not raw['rows']:raise ValueError('개설과목을 한 행 이상 입력하세요.')
   if any((c['sem'],c['grade'],c['block']) not in block_keys for c in raw['rows'] if c['mode']=='선택인원'):raise ValueError('선택과목의 선택군을 선택군 시트에도 등록하세요.')
   dest=owner.legacy.tmp/'엑셀_시작.sisu';write_json(dest,raw);p=sisu_preview(dest);import_sisu(annual,p,p['classes']);messages.append(f'학교 {annual["school"]} · 두 학기 {len(raw["rows"])}개 과목 · 기존 두 학기 입력 교체')
  elif kind=='roster':
   refs=meta['teachers'];byid={t['id']:(sem,t) for sem,v in annual['terms'].items() for t in v['roster']};codes={k:v['id'] for k,v in refs.items()};seen=set();changes={};links={}
   for r,v in excel_records(book,'교사명단'):
    try:
     sem=str(excel_int(v['학기'],'학기',1,2));code=excel_text(v['교사번호']);name=excel_text(v['교사 이름']);dep=excel_text(v['교과']);problem=E.teacher_name_problem(name) if name else '교사 이름이 비어 있습니다.'
     if problem or not dep:raise ValueError(problem or '교과를 입력하세요.')
     if code and code not in refs:raise ValueError('알 수 없는 교사번호입니다. 새 교사는 번호를 비우세요.')
     if code and (refs[code]['id'] not in byid or refs[code]['semester']!=sem):raise ValueError('교사번호·학기가 현재 명단과 다릅니다. 양식을 다시 받으세요.')
     ident=refs[code]['id'] if code else uid()
     if ident in seen:raise ValueError('같은 교사번호가 두 번 나옵니다.')
     seen.add(ident);old=byid.get(ident,(sem,dict(id=ident,name='',bucket=dep,link='',auto_link=False)))[1];teacher=copy.deepcopy(old);care=excel_text(v['육아시간']) or '없음'
     if care not in E.CHILDCARE_TYPES:raise ValueError('육아시간을 목록에서 선택하세요.')
     days=excel_text(v['육아 요일'])
     if any(ch not in DAYS+', /·' for ch in days):raise ValueError('육아 요일은 월,화,수,목,금으로 입력하세요.')
     teacher.update(name=name,bucket=dep,target=excel_int(v['권장 시수'] or 19,'권장 시수',1,60),childcare=care,childcare_days=days,note=excel_text(v['비고']));changes[ident]=(sem,teacher);links[ident]=excel_text(v['연결 교사번호'])
    except ValueError as error:raise ValueError(f'교사명단 {r}행: {error}') from error
   if not changes:raise ValueError('입력한 교사가 없습니다.')
   # 같은 이름으로 연결된 교사는 한 학기 이름만 고쳐도 함께 바꾼다.
   for ident,(sem,t) in list(changes.items()):
    old=byid.get(ident,(sem,{}))[1];mate=old.get('link')
    if mate in byid and old.get('name') and t['name']!=old['name'] and byid[mate][1]['name']==old['name']:
     msem,original=byid[mate];updated=copy.deepcopy(changes.get(mate,(msem,original))[1])
     if updated['name']==original['name']:updated['name']=t['name'];changes[mate]=(msem,updated)
   for sem,current in annual['terms'].items():
    current['roster']=[changes.get(t['id'],(sem,t))[1] for t in current['roster']]+[t for ident,(s,t) in changes.items() if s==sem and ident not in byid];names=[t['name'] for t in current['roster']]
    if len(names)!=len(set(names)):raise ValueError(f'{sem}학기: 같은 교사 이름이 두 번 있습니다.')
   allnew={t['id']:(sem,t) for sem,v in annual['terms'].items() for t in v['roster']}
   for ident,code in links.items():
    sem,t=allnew[ident];target=codes.get(code,'')
    if code and (target not in allnew or allnew[target][0]==sem):raise ValueError('연결 교사번호는 반대 학기의 등록 교사번호여야 합니다.')
    if t.get('link') in allnew and allnew[t['link']][1].get('link')==ident:allnew[t['link']][1]['link']=''
    t['link']='';t['auto_link']=False
   used=set()
   for ident,code in links.items():
    if not code:continue
    target=codes[code];sem,t=allnew[ident];mate=allnew[target][1]
    if mate.get('link') not in ('',ident) or target in used and mate.get('link')!=ident:raise ValueError('한 교사에 여러 명을 연결할 수 없습니다.')
    t['link']=target;mate['link']=ident;used.add(target)
   for sem,current in annual['terms'].items():
    aa,bb=decode_books(current);original=owner.annual['terms'][sem];was_fresh=bool(original.get('result_signature')) and original['result_signature']==work_signature(original,*decode_books(original));pairs=[(old['name'],next(t for t in current['roster'] if t['id']==old['id'])['name']) for old in original['roster']];pairs=[(old,new) for old,new in pairs if old and old!=new];nonname=any({k:v for k,v in old.items() if k not in ('name','link','auto_link','placeholder_name','note')}!={k:v for k,v in next(t for t in current['roster'] if t['id']==old['id']).items() if k not in ('name','link','auto_link','placeholder_name','note')} for old in original['roster']) or len(original['roster'])!=len(current['roster'])
    if pairs and current.get('result') and Path(current['result']).is_file():
     copy_path=owner.legacy.tmp/f'엑셀_이름변경_{sem}_{uid()[:8]}.xlsx';shutil.copy2(current['result'],copy_path);current['result']=str(copy_path)
    renames=[(old,'임시'+uid()[:12],new) for old,new in pairs]
    for old,temp,new in renames:rename_term_references(current,aa,bb,old,temp)
    for old,temp,new in renames:rename_term_references(current,aa,bb,temp,new)
    sync_roster(current,aa,bb);encode_books(current,aa,bb);current['moves_dirty']=True
    if was_fresh and not nonname:current['result_signature']=work_signature(current,aa,bb)
   messages.append(f'교사 {len(changes)}명 입력 · 기존 수업의 이름 변경 반영 · 빠진 행은 유지')
  elif kind=='school':
   school=list(excel_records(book,'학교정보'))
   if len(school)!=1:raise ValueError('학교정보 시트에는 학교 정보 한 행이 필요합니다.')
   v=school[0][1];annual['school']=excel_text(v['학교 이름']);annual['year']=excel_int(v['학년도'],'학년도',2000,2200)
   if not annual['school']:raise ValueError('학교 이름을 입력하세요.')
   seen=set();books={sem:decode_books(t) for sem,t in annual['terms'].items()}
   for r,v in excel_records(book,'학급교시'):
    sem=str(excel_int(v['학기'],'학기',1,2));g=str(excel_int(v['학년'],'학년',1,3));key=(sem,g)
    if key in seen:raise ValueError(f'학급교시 {r}행: 학기·학년이 중복됩니다.')
    seen.add(key);t=annual['terms'][sem];t['settings']['class_counts'][g]=excel_int(v['학급 수'],'학급 수',1,16);t['grade_periods'][g]={d:excel_int(v[d],d+' 마지막 교시',1,9) for d in DAYS};acts=[x.strip() for x in excel_text(v['창체']).split(',') if x.strip()]
    if any(not re.fullmatch('[월화수목금][1-9]',x) or int(x[1:])>t['grade_periods'][g][x[0]] for x in acts):raise ValueError(f'학급교시 {r}행: 창체를 요일·교시 범위 안에서 입력하세요.')
    t['settings']['activities'][g]=acts
   if seen!={(s,str(g)) for s in ('1','2') for g in (1,2,3)}:raise ValueError('학급교시에는 두 학기·세 학년의 6개 행이 필요합니다.')
   weights=set();seen_sem=set()
   for r,v in excel_records(book,'학교설정'):
    sem=str(excel_int(v['학기'],'학기',1,2));s=annual['terms'][sem]['settings']
    if sem in seen_sem:raise ValueError('학교설정의 학기가 중복됩니다.')
    seen_sem.add(sem);last=excel_text(v['육아 마지막 교시 기준'])
    if last not in E.CHILDCARE_LAST_OPTIONS:raise ValueError('육아 마지막 교시 기준을 목록에서 선택하세요.')
    s.update(lunch_after=excel_int(v['점심 전 마지막 교시'],'점심 전 교시',1,7),pe_max=excel_int(v['체육 동시 최대'],'체육 동시 최대',1,20),childcare_last=last,block_labels=[x.strip() for x in excel_text(v['수업 없는 칸 이름']).split(',') if x.strip()]);weights.add(excel_int(v['학기간 반영 강도'],'학기간 반영 강도',0,3))
   if len(weights)!=1 or seen_sem!={'1','2'}:raise ValueError('학교설정에는 두 학기의 행과 같은 학기간 반영 강도가 필요합니다.')
   annual['history_weight']=weights.pop()
   for sem,t in annual['terms'].items():
    aa,bb=books[sem];s=t['settings'];s.update(school_name=annual['school'],year=annual['year'],periods={d:max(t['grade_periods'][g][d] for g in ('1','2','3')) for d in DAYS});E.resize_books(aa,bb,s);E.write_settings(aa,s)
    for row in aa['Sheet1'].iter_rows(min_row=2):
     key=E.class_key(row[0].value)
     if not key:continue
     for cell in row[1:]:
      slot=E.slot_key(aa['Sheet1'].cell(1,cell.column).value)
      if slot and slot[1]>t['grade_periods'][str(key[0])][slot[0]] and cell.value not in (None,'','수업없음'):raise ValueError(f'{sem}학기 {key[0]}-{key[1]} {slot[0]}{slot[1]}: 교시를 줄이기 전에 기존 배치를 지우세요.')
      if slot and slot[1]<=t['grade_periods'][str(key[0])][slot[0]] and cell.value=='수업없음':cell.value=None
    t['moves_dirty']=True;encode_books(t,aa,bb)
   messages.append('학교 이름·두 학기 학급·교시·창체 설정 적용')
  elif kind=='normal':
   refs=meta['lessons'];index={};seen=set();count=0
   for sheet in E.subject_sheet_names(b):
    ws=b[sheet]
    for row in range(2,ws.max_row+1):
     if ws.cell(row,6).value or not ws.cell(row,3).value:continue
     key='normal:'+sheet+':'+json.dumps([ws.cell(row,c).value for c in (1,5,3,2)],ensure_ascii=False,separators=(',',':'));index[key]=(sheet,row)
   for r,v in excel_records(book,'반별과목'):
    try:
     code=excel_text(v['수업번호']);g=excel_int(v['학년'],'학년',1,3);home=excel_int(v['반'],'반',1,term['settings']['class_counts'][str(g)]);name=excel_text(v['과목']);dep=excel_text(v['교과']);h=excel_int(v['학점'],'학점',1,12)
     if not name or not dep:raise ValueError('과목·교과를 입력하세요.')
     if code and (code not in refs or refs[code] not in index):raise ValueError('수업번호의 원본이 달라졌습니다. 현재 표에서 양식을 다시 받으세요.')
     sheet={'국어':'국어','수학':'수학','영어':'영어','사회':'사회','과학':'과학'}.get(dep.split('(')[0],'교양');key='normal:'+sheet+':'+json.dumps([g,home,name,dep],ensure_ascii=False,separators=(',',':'));target=index[refs[code]] if code else index.get(key,(sheet,b[sheet].max_row+1));oldkey=refs.get(code,key)
     if target in seen:raise ValueError('같은 반·과목 행이 두 번 나옵니다.')
     key='normal:'+target[0]+':'+json.dumps([g,home,name,dep],ensure_ascii=False,separators=(',',':'));seen.add(target);parts=excel_parts(v,h,term['roster'],teachers_for(name,dep,term['roster'],term['extras'].get(oldkey,[])));values=[g,dep,name,h,home,None]+[x for n in range(4) for x in ((parts[n]['teacher'],parts[n]['hours']) if n<len(parts) else (None,None))]
     for c,value in enumerate(values,1):b[target[0]].cell(target[1],c).value=value
     if oldkey!=key and oldkey in term['extras']:term['extras'][key]=term['extras'].pop(oldkey)
     index[key]=target;count+=1
    except ValueError as error:raise ValueError(f'반별과목 {r}행: {error}') from error
   if not count:raise ValueError('입력한 수업이 없습니다.')
   encode_books(term,a,b);messages.append(f'{count}개 반별 수업 입력 · 양식에 없는 행은 유지')
  elif kind=='moving':
   if '이동수업표' not in book:raise ValueError('이동수업표 시트가 없습니다.')
   waves={w['id']:w for w in term['waves']};sheet=book['이동수업표'];count=0
   if [sheet.cell(4,c).value for c in range(1,len(meta['matrix_headers'])+1)]!=meta['matrix_headers']:raise ValueError('교실 열 머리글은 유지하세요. 현재 표에서 양식을 다시 받을 수 있습니다.')
   for r,expected in enumerate(meta['matrix_layout'],5):
    if [sheet.cell(r,c).value for c in range(1,6)]!=expected:raise ValueError(f'이동수업표 {r}행: 차수·입력 구분 행은 이동하거나 수정하지 마세요.')
   for structure in meta['structures']:
    if structure['id'] not in waves or excel_structure(waves[structure['id']])!=structure:raise ValueError('이동수업의 차수 구성이 바뀌었습니다. 새 양식을 받으세요.')
   for loc in meta['matrix']:
    w=waves[loc['wave']];s=next(x for x in w['sections'] if x['id']==loc['section']);r,c=loc['row'],loc['column'];values={}
    if excel_text(sheet.cell(r,c).value)!=s['subject']:raise ValueError(f'이동수업표 {r}행: 과목은 프로그램에서 수정한 뒤 양식을 다시 받으세요.')
    for n in range(w['hours']):
     for offset,key in ((1,f'교사{n+1}'),(2,f'시수{n+1}')):
      cell=sheet.cell(r+2*n+offset,c)
      if cell.data_type=='f':raise ValueError(f'이동수업표!{cell.coordinate}: 값으로 입력하세요.')
      values[key]=cell.value
    try:s['teachers']=excel_parts(values,w['hours'],term['roster'],teachers_for(s['subject'],s['bucket'],term['roster'],term['extras'].get(s['id'],[])),w['hours'])
    except ValueError as error:raise ValueError(f'이동수업표!{get_column_letter(c)}{r+1} · {s["subject"]}: {error}') from error
    count+=1
   term['moves_dirty']=True;messages.append(f'이동수업 {count}분반 교사 배정 · 차수 구성 유지')
  elif kind=='simple':
   original=section_specs(term,annual.get('sisu_source',{}));lookup={(s['grade'],s['block'],s['name'],s['hours']):s for s in original};changes={};periods={};split=False
   for r,v in excel_records(book,'분반차수'):
    g=excel_int(v['학년'],'학년',1,3);h=excel_int(v['학점'],'학점',1,5);key=(g,excel_text(v['선택군']),excel_text(v['과목']),h)
    if key not in lookup or key in changes:raise ValueError(f'분반차수 {r}행: 원본 과목·학점이 다르거나 중복됩니다.')
    spec=copy.deepcopy(lookup[key]);spec['sections']=excel_int(v['분반 수'],'분반 수',0,100);spec['periods']=excel_int(v['차수 수'],'차수 수',1,10);group=(g,spec['block'],h)
    if group in periods and periods[group]!=spec['periods']:raise ValueError(f'분반차수 {r}행: 같은 선택군·학점의 차수 수가 다릅니다.')
    periods[group]=spec['periods'];changes[key]=spec;allow=excel_text(v['차수 분리 허용'])
    if allow not in ('예','아니오'):raise ValueError(f'분반차수 {r}행: 차수 분리는 예·아니오로 선택하세요.')
    if spec['sections']>spec['periods'] and allow!='예':raise ValueError(f'분반차수 {r}행: 분반 수가 차수보다 많아 차수 분리 허용이 필요합니다.')
    split=split or allow=='예'
   grades={key[0] for key in changes}
   if not grades:raise ValueError('분반 수를 입력하세요.')
   if {key for key in lookup if key[0] in grades}!=set(changes):raise ValueError('대상 학년의 선택과목 행을 모두 유지하세요. 개설하지 않는 과목은 분반 수를 0으로 입력합니다.')
   remove_imported_grade_homes(term,b,grades);preview=make_simple(term,annual['sisu_source'],list(changes.values()),split);old_ids={s['id'] for w in term['waves'] if w['grade'] in grades for s in w['sections']};term['waves']=[w for w in term['waves'] if w['grade'] not in grades]+preview;term['waves'].sort(key=lambda w:w['grade']);term['students']=[s for s in term['students'] if int(s['grade']) not in grades];term['choice_reference']=[s for s in term.get('choice_reference',[]) if int(s['grade']) not in grades]
   for ident in old_ids:term['extras'].pop(ident,None)
   remember_simple_specs(term,list(changes.values()))
   term['moves_dirty']=True;messages.append(', '.join(f'{g}학년' for g in sorted(grades))+f' 가상 표 {len(preview)}차수로 교체 · 기존 담당 배정과 학생 연결 초기화')
  elif kind=='choices':
   refs=[];keys=set();grades=set()
   for r,v in excel_records(book,'학생선택'):
    g=excel_int(v['학년'],'학년',2,3);ident=excel_text(v['진급 전 학번']);name=excel_text(v['이름']);chosen=[x.strip() for x in excel_text(v['선택과목(쉼표)']).split(',') if x.strip()]
    if isinstance(v['진급 전 학번'],(int,float)):ident=str(int(v['진급 전 학번']))
    if not re.fullmatch(r'\d{4,5}',ident) or not name or not chosen or (g,ident) in keys:raise ValueError(f'학생선택 {r}행: 학번·이름·선택과목 또는 중복 학번을 확인하세요.')
    known={c['name'] for c in term['courses'] if c['grade']==g}
    if not set(chosen)<=known:raise ValueError(f'학생선택 {r}행: 현재 학년·학기에 없는 선택과목입니다: '+', '.join(set(chosen)-known))
    keys.add((g,ident));grades.add(g);refs.append(dict(grade=g,previous_id=ident,name=name,selections={str(owner.semester):chosen}))
   if not refs:raise ValueError('입력한 학생이 없습니다.')
   term['choice_reference']=[s for s in term.get('choice_reference',[]) if s['grade'] not in grades]+refs;validate_choice_reference(term);messages.append(f'{len(refs)}명 선택 내역 입력 · 개인 시간표에는 분반 배정 자료가 추가로 필요')
  elif kind=='conditions':
   ws=a['Sheet1'];rows={E.class_key(row[0].value):row[0].row for row in ws.iter_rows(min_row=2) if E.class_key(row[0].value)};cols={E.slot_key(c.value):c.column for c in ws[1] if E.slot_key(c.value)};seen=set();count=0
   for r,v in excel_records(book,'편성조건'):
    try:
     g=excel_int(v['학년'],'학년',1,3);homes=range(1,term['settings']['class_counts'][str(g)]+1) if excel_text(v['반'])=='전체' else [excel_int(v['반'],'반',1,term['settings']['class_counts'][str(g)])];day=excel_text(v['요일'])
     if day not in DAYS or len(day)!=1:raise ValueError('요일은 월·화·수·목·금 중 하나입니다.')
     p=excel_int(v['교시'],'교시',1,term['grade_periods'][str(g)][day]);action=excel_text(v['처리']);subject=excel_text(v['과목']);staff=E.split_table_teacher_names(v['교사'])
     for name in staff:assert_registered(name,term['roster'])
     if action=='교사금지':
      if not staff:raise ValueError('금지할 교사를 입력하세요.')
      text=','.join(staff)
     elif action=='수업고정':
      if not subject or len(staff)>1:raise ValueError('고정 과목과 교사 한 명을 입력하세요. 교사는 비워도 됩니다.')
      for home in homes:
       matching=[list(row) for sh in E.subject_sheet_names(b) for row in b[sh].iter_rows(min_row=2,values_only=True) if row[0]==g and row[4]==home and row[2]==subject and not row[5]]
       if not matching:raise ValueError(f'{g}-{home}의 반별 과목에 없는 과목입니다.')
       if staff and not any(staff[0] in row[6::2] for row in matching):raise ValueError(f'{g}-{home} {subject}의 담당 교사와 다릅니다.')
      text=subject+(f'({staff[0]})' if staff else '')
     elif action=='수업없음':text='수업없음'
     elif action=='비우기':text=None
     else:raise ValueError('처리는 교사금지·수업고정·수업없음·비우기 중 하나입니다.')
     for home in homes:
      key=(g,home,day,p)
      if key in seen:raise ValueError('같은 반·요일·교시의 조건이 중복됩니다.')
      seen.add(key);cell=ws.cell(rows[g,home],cols[day,p]);old=excel_text(cell.value)
      if old and (E.is_ascii_move_code(old) or old in term['settings']['block_labels'] and old!='수업없음'):raise ValueError('이동 차수·창체 등 기존 고정 묶음은 6. 수정 탭의 고정배치표에서 바꾸세요.')
      cell.value=text;count+=1
    except ValueError as error:raise ValueError(f'편성조건 {r}행: {error}') from error
   if not count:raise ValueError('적용할 편성 조건이 없습니다.')
   if '수업없음' not in term['settings']['block_labels']:term['settings']['block_labels'].append('수업없음')
   E.write_settings(a,term['settings']);encode_books(term,a,b);messages.append(f'{count}칸 고정·금지 조건 적용 · 양식에 없는 칸은 유지')
  else:raise ValueError('지원하지 않는 양식입니다.')
  return annual,messages,preview
 finally:book.close()

class WindowsExcelWindow(PlanningWindow):
 def simple_dialog(self):
  if not any(c['elective'] for c in self.term['courses']):raise ValueError('시수 파일의 선택과목을 먼저 불러오세요.')
  dialog=SimpleWaveDialog(self)
  if dialog.exec():
   self.apply_simple_preview(dialog.waves,dialog.selected_grades)
   if {wave['id'] for wave in dialog.waves}<={wave['id'] for wave in self.term['waves']}:
    specs=[]
    for r,spec in enumerate(dialog.specs):
     if spec['grade'] not in dialog.selected_grades:continue
     value=copy.deepcopy(spec);value['sections']=int(dialog.grid.item(r,4).text());value['periods']=int(dialog.grid.item(r,5).text());specs.append(value)
    remember_simple_specs(self.term,specs);self.mark()
 def _excel_bar(self,page,kinds):
  holder=QWidget();flow=backend().FlowLayout(holder,5);choice=QComboBox()
  for kind in kinds:choice.addItem(EXCEL_LABELS[kind],kind)
  choice.setMinimumWidth(165);flow.addWidget(QLabel('엑셀 입력'));flow.addWidget(choice);flow.addWidget(btn('엑셀 양식 저장',lambda:self.guarded(lambda:self.save_excel_dialog(choice.currentData()))));flow.addWidget(btn('작성한 엑셀 불러오기',lambda:self.guarded(lambda:self.load_excel_dialog(choice.currentData()))));self.pages[page].insertWidget(0,holder)
 def build_start(self):super().build_start();self._excel_bar(0,['start'])
 def build_school(self):super().build_school();self._excel_bar(1,['roster','school'])
 def build_normal(self):super().build_normal();self._excel_bar(2,['normal'])
 def build_moving(self):super().build_moving();self._excel_bar(3,['moving','simple','choices'])
 def build_solver_pages(self):super().build_solver_pages();self._excel_bar(4,['conditions']);self._excel_bar(5,['conditions','fixed'])
 def save_excel_dialog(self,kind):
  self.setFocus(Qt.OtherFocusReason);self.stash()
  if kind=='fixed':return self.legacy.export_template('고정배치',True)
  path,_=QFileDialog.getSaveFileName(self,EXCEL_LABELS[kind]+' 엑셀 양식 저장',f'{self.annual["school"] or "학교"}_{self.semester}학기_{EXCEL_LABELS[kind].replace("·","_")}.xlsx','Excel (*.xlsx)')
  if path:
   if not path.lower().endswith('.xlsx'):path+='.xlsx'
   book=build_input_excel(self,kind);backend().atomic_save(book,path,False);book.close();self.status.setText('양식을 저장했습니다. 작성한 뒤 같은 탭에서 불러오세요: '+Path(path).name)
 def load_excel_dialog(self,kind):
  if self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning:raise ValueError('편성을 중단한 뒤 엑셀을 불러오세요.')
  if kind=='fixed':return self.legacy.import_template('고정배치')
  path,_=QFileDialog.getOpenFileName(self,EXCEL_LABELS[kind]+' 불러오기','','Excel (*.xlsx)')
  if path:self.import_excel_path(path,kind)
 def import_excel_path(self,path,kind,confirm=True):
  self.setFocus(Qt.OtherFocusReason);self.stash();annual,messages,preview=read_input_excel(self,path,kind)
  if not self.test_mode and confirm:
   dialog=QDialog(self);dialog.setWindowTitle(EXCEL_LABELS[kind]+' 적용 확인');v=QVBoxLayout(dialog);note=QLabel('\n'.join(messages));note.setWordWrap(True);v.addWidget(note)
   if preview:matrix=QTableWidget();populate_wave_matrix(matrix,preview);v.addWidget(matrix,1);dialog.resize(1060,650)
   buttons=QDialogButtonBox(QDialogButtonBox.Apply|QDialogButtonBox.Cancel);buttons.button(QDialogButtonBox.Apply).setText('검사한 내용 적용');buttons.button(QDialogButtonBox.Apply).clicked.connect(dialog.accept);buttons.rejected.connect(dialog.reject);v.addWidget(buttons)
   if not dialog.exec():return False
  self.annual=annual;self.restore_active();self.mark();self.status.setText('엑셀 입력 완료: '+' / '.join(messages));return True


# 선택해서 실행하는 교과별 임의 배정. 파일을 읽을 때에는 실행하지 않는다.
import random

def teacher_assignment_plan(term,subjects,normal_rows=(),section_ids=(),table=None,seed=None):
 rng=random.Random(seed);roster={t['name']:t for t in term['roster'] if t['name'] and not backend().teacher_name_problem(t['name'])};load=Counter();courses=defaultdict(set);grades=defaultdict(set);busy=defaultdict(set);issues=[];changes=[];kept=0;E=backend()
 def remember(name,g,subject,h):
  if name in roster and h>0:load[name]+=h;courses[name].add((g,subject));grades[name].add(g)
 def amount(value):
  try:return integer(value,'담당 시수',1,12)
  except ValueError:return 0
 for sheet in E.subject_sheet_names(subjects):
  for row in subjects[sheet].iter_rows(min_row=2,values_only=True):
   if not row[2] or row[5]:continue
   for n in range(4):
    if len(row)>7+2*n:remember(str(row[6+2*n] or ''),row[0],str(row[2]),amount(row[7+2*n]))
 for wave in term['waves']:
  for section in wave['sections']:
   offset=0
   for part in section.get('teachers',[]):
    name=str(part.get('teacher') or '');h=amount(part.get('hours'));remember(name,wave['grade'],section['subject'],h)
    for hour in range(offset,min(wave['hours'],offset+h)):busy[wave['sync'],hour].add(name)
    offset+=h
 def eligible(subject,bucket,key):return [n for n in teachers_for(subject,bucket,term['roster'],term['extras'].get(key,[])) if n in roster]
 def score(name,g,subject,h):
  try:target=integer(roster[name].get('target') or 19,'권장 시수',1,60)
  except ValueError:target=19
  before=load[name]/target;after=(load[name]+h)/target
  return 40*(after*after-before*before)+(1.5 if (g,subject) not in courses[name] else 0)+(3 if grades[name] and g not in grades[name] else 0)+rng.random()*.3
 def key_for(sheet,row,ws):return 'normal:'+sheet+':'+json.dumps([ws.cell(row,c).value for c in (1,5,3,2)],ensure_ascii=False,separators=(',',':'))

 # 고정 배치표가 이미 특정 담당을 지정했다면 그 담당을 우선 보존한다.
 fixed=defaultdict(set);known={str(row[2]) for sh in E.subject_sheet_names(subjects) for row in subjects[sh].iter_rows(min_row=2,values_only=True) if row[2]}
 if table is not None:
  for row in table['Sheet1'].iter_rows(min_row=2):
   home=E.class_key(row[0].value)
   if not home:continue
   for cell in row[1:]:
    subject,teacher=E.parse_fixed_subject(str(cell.value or ''),known)
    if subject and teacher:fixed[home[0],home[1],subject].add(teacher)
 jobs=[]
 for sheet,row in normal_rows:
  ws=subjects[sheet];g=ws.cell(row,1).value;home=ws.cell(row,5).value;subject=str(ws.cell(row,3).value or '');label=f'{g}-{home} {subject}'
  if any(ws.cell(row,c).value not in (None,'') for c in range(7,15)):kept+=1;continue
  try:g=integer(g,'학년',1,3);h=integer(ws.cell(row,4).value,'학점',1,12)
  except ValueError as error:issues.append(label+': '+str(error));continue
  if not subject:issues.append(label+': 과목명이 비었습니다.');continue
  key=key_for(sheet,row,ws);names=eligible(subject,str(ws.cell(row,2).value or '분배 필요'),key);forced=fixed[g,home,subject]
  if len(forced)>1:issues.append(label+': 고정표의 복수 교사 시수를 직접 배분하세요.');continue
  if forced:names=[n for n in names if n in forced]
  if not names:issues.append(label+': 해당 교과의 등록 교사 또는 고정표의 담당 교사를 확인하세요.');continue
  jobs.append(dict(kind='normal',sheet=sheet,row=row,grade=g,subject=subject,hours=h,names=names,key=key))
 # 선택 폭이 좁은 과목부터 처리하고, 같은 조건의 반은 순서를 섞는다.
 rng.shuffle(jobs);jobs.sort(key=lambda j:(len(j['names']),-j['hours'],j['grade'],j['subject']))
 for job in jobs:
  name=min(job['names'],key=lambda n:score(n,job['grade'],job['subject'],job['hours']));part=dict(teacher=name,hours=job['hours']);changes.append(dict(job,teachers=[part]));remember(name,job['grade'],job['subject'],job['hours'])

 target=set(section_ids);groups=defaultdict(list)
 for wave in term['waves']:
  for section in wave['sections']:
   if section['id'] not in target:continue
   if any(p.get('teacher') or p.get('hours') for p in section.get('teachers',[])):kept+=1;continue
   names=eligible(section['subject'],section['bucket'],section['id']);job=dict(kind='moving',wave=wave,section=section,grade=wave['grade'],subject=section['subject'],hours=wave['hours'],names=names)
   if not names:issues.append(wave_caption(wave)+' '+section['subject']+': 해당 교과의 등록 교사가 없습니다.');continue
   groups[wave['sync']].append(job)
 for sync,jobs in groups.items():
  # 동시 편성 ID가 같은 다른 학년·분리 표의 기존 담당도 함께 피한다.
  options={i:[name for name in job['names'] if all(name not in busy[sync,h] for h in range(job['hours']))] for i,job in enumerate(jobs)};rank={i:sorted(names,key=lambda n:score(n,jobs[i]['grade'],jobs[i]['subject'],jobs[i]['hours'])) for i,names in options.items()};assigned={}
  def match(i,visited):
   for name in rank[i]:
    if name in visited:continue
    visited.add(name)
    if name not in assigned or match(assigned[name],visited):assigned[name]=i;return True
   return False
  order=list(range(len(jobs)));rng.shuffle(order);order.sort(key=lambda i:len(options[i]))
  for i in order:match(i,set())
  found={i:name for name,i in assigned.items()}
  for i,name in found.items():
   job=jobs[i];parts=[dict(teacher=name,hours=job['hours'])];changes.append(dict(job,teachers=parts));remember(name,job['grade'],job['subject'],job['hours'])
   for h in range(job['hours']):busy[sync,h].add(name)
  for i,job in enumerate(jobs):
   if i in found:continue
   # 기존 분반이 2+1처럼 나뉘어 한 명의 전담이 불가능하면, 연속된 시수
   # 구간으로 나눠 맡을 조합을 찾는다. 한 교사는 한 구간만 맡는다.
   nodes=[0]
   def cover(position,used,parts,limit):
    nodes[0]+=1
    if position==job['hours']:return parts
    if len(parts)>=limit or nodes[0]>3000:return None
    free=[name for name in job['names'] if name not in used and name not in busy[sync,position]];free.sort(key=lambda n:score(n,job['grade'],job['subject'],job['hours']-position))
    for name in free:
     end=position
     while end<job['hours'] and name not in busy[sync,end]:end+=1
     for stop in range(end,position,-1):
      result=cover(stop,used|{name},parts+[dict(teacher=name,hours=stop-position)],limit)
      if result:return result
    return None
   parts=None
   for limit in range(2,min(job['hours'],len(job['names']))+1):
    parts=cover(0,set(),[],limit)
    if parts or nodes[0]>3000:break
   if parts:
    changes.append(dict(job,teachers=parts));offset=0
    for p in parts:
     remember(p['teacher'],job['grade'],job['subject'],p['hours'])
     for hour in range(offset,offset+p['hours']):busy[sync,hour].add(p['teacher'])
     offset+=p['hours']
   else:issues.append(wave_caption(job['wave'])+' '+job['subject']+': 동시 담당 가능한 교사가 부족합니다. 교사 수·시수 배분·차수 분리를 확인하세요.')
 return dict(changes=changes,issues=issues,kept=kept,loads=dict(load))

class OptionalTeacherWindow(WindowsExcelWindow):
 def build_normal(self):
  super().build_normal();button=btn('빈 수업 교과 교사 임의 배정',lambda:self.guarded(lambda:self.assign_teachers('normal')));button.setToolTip('현재 학년·교과·과목 필터에 보이는 완전히 빈 수업만 배정합니다. 기존 담당은 유지하고 해당 교과의 등록 교사를 사용합니다.');self.pages[2].itemAt(0).widget().layout().addWidget(button)
 def build_moving(self):
  super().build_moving();button=btn('빈 분반 교과 교사 임의 배정',lambda:self.guarded(lambda:self.assign_teachers('moving')));button.setToolTip('현재 학년·차수·과목 필터의 빈 분반만 배정합니다. 연결된 차수의 기존 담당과 겹치지 않도록 하며 필요하면 시수를 나눕니다.');self.pages[3].itemAt(0).widget().layout().addWidget(button)
 def assign_teachers(self,kind,seed=None):
  if self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning:raise ValueError('편성을 중단한 뒤 교사를 배정하세요.')
  self.setFocus(Qt.OtherFocusReason);self.stash();rows=[];sections=[]
  if kind=='normal':rows=[ref for i,ref in enumerate(self.normal_refs) if not self.normal_grid.isRowHidden(i)]
  else:
   subject=self.move_subject_filter.currentData();sections=[sec['id'] for wave in self.visible_waves for sec in wave['sections'] if not subject or sec['subject']==subject]
  plan=teacher_assignment_plan(self.term,self.legacy.subjects,rows,sections,self.legacy.table,seed)
  for change in plan['changes']:
   if change['kind']=='normal':
    ws=self.legacy.subjects[change['sheet']];row=change['row']
    for c in range(7,15):ws.cell(row,c).value=None
    ws.cell(row,7).value=change['teachers'][0]['teacher'];ws.cell(row,8).value=change['teachers'][0]['hours']
   else:change['section']['teachers']=change['teachers'];self.term['moves_dirty']=True
  if plan['changes']:self.fill_normal();self.fill_moves();self.stash();self.legacy.edited();self.mark()
  text=f'교과 교사 임의 배정 {len(plan["changes"])}개 · 기존 배정 유지 {plan["kept"]}개 · 미배정 {len(plan["issues"])}개';self.status.setText(text);self.last_teacher_assignment=plan
  if plan['issues'] and not self.test_mode:QMessageBox.information(self,'임의 배정 결과',text+'\n\n'+'\n'.join(plan['issues'][:16])+('\n외 '+str(len(plan['issues'])-16)+'건' if len(plan['issues'])>16 else ''))
  return plan



# .sisu의 현재 정원과 조정안을 구분하며, 항상 조정 후 인원으로 시작한다.
STAFF_DELTA_KEYS=('delta','delta_t','delta_s1','delta_s2')

def select_staffing_scenario(raw,requested=None):
 scenarios=raw.get('scenarios')
 if scenarios is None:scenarios=[]
 if not isinstance(scenarios,list) or any(not isinstance(s,dict) for s in scenarios):raise ValueError('시수 파일의 정원 조정안 형식을 확인하세요.')
 if not scenarios:return None,None
 if requested is None or requested==-1:
  active=raw.get('active');index=active if isinstance(active,int) and not isinstance(active,bool) and 0<=active<len(scenarios) else 0
 else:index=integer(requested,'조정안 번호',0,len(scenarios)-1)
 return index,scenarios[index]

def adjusted_staff_counts(raw,change):
 def mapping(value,label):
  if value is None:return {}
  if not isinstance(value,dict):raise ValueError(label+': 교과별 정원 형식이 올바르지 않습니다.')
  return value
 def number(value,label):
  try:value=float(value or 0)
  except (TypeError,ValueError):raise ValueError(label+': 숫자를 입력하세요.')
  if not math.isfinite(value):raise ValueError(label+': 유한한 숫자가 필요합니다.')
  return value
 teachers=mapping(raw.get('teachers'),'현재 교사 수');temps=mapping(raw.get('temps'),'기간제');seasons=mapping(raw.get('temps_s'),'학기별 기간제');change=change or {};deltas={key:mapping(change.get(key),key) for key in STAFF_DELTA_KEYS};buckets=set(teachers)|set(temps)|set(seasons)
 for values in deltas.values():buckets.update(values)
 counts={'1':{},'2':{}}
 for bucket in sorted(buckets):
  total=number(teachers.get(bucket),bucket+' 현재 교사 수');temporary=number(temps.get(bucket),bucket+' 기간제');season=seasons.get(bucket) or [0,0]
  if not isinstance(season,(list,tuple)) or len(season)!=2:raise ValueError(bucket+': 학기별 기간제는 1·2학기 두 값이 필요합니다.')
  first=number(season[0],bucket+' 1학기 기간제');second=number(season[1],bucket+' 2학기 기간제')
  # 계산기 regular()·sc_counts()와 같은 식이다. 학기 기간제는 연평균
  # 합계에서 0.5명씩 빼고, 실제 근무하는 학기에는 한 명씩 더한다.
  regular=max(0.0,total-temporary-(first+second)/2)
  regular=max(0.0,regular+number(deltas['delta'].get(bucket),bucket+' 정교사 증감'));temporary=max(0.0,temporary+number(deltas['delta_t'].get(bucket),bucket+' 기간제 증감'))
  for sem,seasonal in (('1',first),('2',second)):
   seasonal=max(0.0,seasonal+number(deltas['delta_s'+sem].get(bucket),bucket+f' {sem}학기 기간제 증감'));counts[sem][bucket]=integer(regular+temporary+seasonal,bucket+f' {sem}학기 조정 교사 수',0,100)
 return counts

def read_adjusted_sisu_data(raw,scenario=None):
 if not isinstance(raw,dict) or raw.get('app')!='정원·시수 계산기':raise ValueError('시수 계산기 .sisu 파일을 선택하세요.')
 settings=raw.get('settings',{});classes={str(g):integer(settings.get('classes_now',{}).get(str(g),8),'학급 수',1,16) for g in (1,2,3)};index,change=select_staffing_scenario(raw,scenario);counts=adjusted_staff_counts(raw,change);courses=[]
 for row in raw.get('rows',[]):
  if not row.get('include',True) or not float(row.get('credits') or 0):continue
  courses.append(dict(id=str(row['id']),grade=integer(row['grade'],'학년',1,3),semester=integer(row['sem'],'학기',1,2),name='진로' if row.get('career') else str(row['name']).strip(),hours=integer(row['credits'],'학점',1,12),bucket=str(row.get('dept') or '분배 필요'),elective=row.get('mode')=='선택인원',mode=row.get('mode','학급수'),block=str(row.get('block','')),sections=row.get('actual'),demand=row.get('students')))
 origin=dict(kind='adjusted' if change is not None else 'stored',scenario_index=index,scenario_name=(str(change.get('name') or f'조정안{index+1}') if change is not None else '조정안 없음 · 저장 정원'),semester_counts=copy.deepcopy(counts))
 return dict(raw=raw,school=str(settings.get('school_name','')),year=integer(settings.get('year',2027),'학년도',2000,2200),classes=classes,counts=counts,courses=courses,staffing_source=origin)

class AdjustedStaffWindow(OptionalTeacherWindow):
 def build_start(self):
  super().build_start();self.scenario.blockSignals(True);self.scenario.clear();self.scenario.addItem('조정 정원 · 파일을 먼저 읽으세요',None);self.scenario.setEnabled(False);self.scenario.blockSignals(False)
 def read_sisu(self):
  self.preview_data=None;path=Path(self.sisu_path.text());contents=path.read_bytes();raw=json.loads(contents.decode('utf-8-sig'));key=(str(path.resolve()),hashlib.sha256(contents).hexdigest());same=getattr(self,'_staffing_preview_key',None)==key;selected=self.scenario.currentData() if same else None;confirmed={g:s.value() for g,s in self.import_classes.items()} if same else None;p=read_adjusted_sisu_data(raw,selected)
  self.scenario.blockSignals(True);self.scenario.clear()
  for i,change in enumerate(raw.get('scenarios') or []):self.scenario.addItem('조정 후 정원 · '+str(change.get('name') or f'조정안{i+1}'),i)
  if self.scenario.count()==0:self.scenario.addItem('조정안 없음 · 저장 정원',None)
  self.scenario.setCurrentIndex(max(0,self.scenario.findData(p['staffing_source']['scenario_index'])));self.scenario.setEnabled(self.scenario.count()>1);self.scenario.blockSignals(False);self.preview_data=p;self._staffing_preview_key=key
  adjusted=p['staffing_source']['kind']=='adjusted';basis='조정 후 정원' if adjusted else '조정안 없음 · 파일의 저장 정원';detail='정교사·기간제·학기별 기간제 증감 반영' if adjusted else '조정안이 없는 파일이므로 저장된 교사 수 사용';self.import_school.setText(f'{p["school"]} · {p["year"]}학년도 · 개설 과목 행 {len(p["courses"])}개\n{basis}: 1학기 {sum(p["counts"]["1"].values())}명 / 2학기 {sum(p["counts"]["2"].values())}명 · {detail}')
  for g,s in self.import_classes.items():s.setValue(confirmed[g] if confirmed else p['classes'][g])
  self.import_counts.setHorizontalHeaderLabels(['교과','1학기 '+('조정' if adjusted else '저장')+' 교사 수','2학기 '+('조정' if adjusted else '저장')+' 교사 수']);self.import_counts.setRowCount(0)
  for bucket in sorted(set(p['counts']['1'])|set(p['counts']['2'])):
   r=self.import_counts.rowCount();self.import_counts.insertRow(r)
   for c,value in enumerate((bucket,p['counts']['1'].get(bucket,0),p['counts']['2'].get(bucket,0))):self.import_counts.setItem(r,c,item(value,False))
 def apply_sisu(self):
  # 적용 직전 다시 읽되 같은 파일에서 확인한 학급 수는 유지한다.
  self.read_sisu()
  if self.changed and not self.test_mode and QMessageBox.question(self,'새 연간 입력','현재 두 학기를 시수 파일의 조정 정원으로 새로 만듭니다. 기존 작업은 먼저 저장하세요. 적용할까요?')!=QMessageBox.Yes:return
  import_sisu(self.annual,self.preview_data,{g:s.value() for g,s in self.import_classes.items()});self.restore_active();self.mark();self.nav.setCurrentRow(1);origin=self.preview_data['staffing_source'];basis='조정 후 정원' if origin['kind']=='adjusted' else '조정안 없음 · 저장 정원';self.status.setText(basis+'으로 두 학기 교과별 교사 명단을 만들었습니다. 담당 수업은 기본 미배정입니다.')


# 교과 분류의 표준 표기와 이동수업 입력 오류 위치 안내.
from PySide6.QtWidgets import QTextBrowser

def canonical_subject_department(value):
 if value is None or isinstance(value,float) and math.isnan(value):return ''
 text=str(value).strip();key=re.sub(r'[\s·ㆍ.]','',text)
 aliases={name+suffix:name+'과' for name in ('국어','영어','수학','사회','과학','체육','음악','미술','정보','한문','일본어','중국어','제2외국어') for suffix in ('','과')}
 aliases.update({'기술가정':'기술·가정과','기술가정과':'기술·가정과'})
 if key in aliases:return aliases[key]
 if re.fullmatch(r'사회\((공통|역사|윤리|지리|일반사회)\)',key):return '사회과'
 if re.fullmatch(r'과학\((공통|물리|물리학|화학|생명과학|생물|지구과학)\)',key):return '과학과'
 return text

def moving_teacher_conflicts(term):
 """입력 순서대로 이어지는 담당 시수 중 같은 동시 편성 시간의 중복만 찾는다."""
 slots=defaultdict(list)
 for wave in term['waves']:
  for section in wave['sections']:
   offset=0
   for part in section.get('teachers',[]):
    hours=integer(part.get('hours'),'분반 담당 시수',1,wave['hours']);teacher=str(part.get('teacher') or '').strip()
    for hour in range(offset,min(offset+hours,wave['hours'])):
     if teacher:slots[wave['sync'],hour,teacher].append((wave,section))
    offset+=hours
 grouped={}
 for (sync,hour,teacher),refs in slots.items():
  unique={(wave['id'],sec['id']):(wave,sec) for wave,sec in refs}
  if len(unique)<2:continue
  key=(sync,teacher,tuple(sorted(unique)))
  if key not in grouped:
   locations=[]
   for wave,sec in unique.values():
    locations.append(dict(wave_id=wave['id'],section_id=sec['id'],grade=wave['grade'],caption=wave_caption(wave),room=sec['room'],subject=sec['subject'],allocation=' + '.join(f'{p["teacher"]} {p["hours"]}시간' for p in sec['teachers'])))
   grouped[key]=dict(teacher=teacher,hours=[],refs=locations)
  grouped[key]['hours'].append(hour+1)
 result=[];semester=term['settings'].get('semester','')
 for conflict in grouped.values():
  conflict['hours'].sort();conflict['detail']=f'{conflict["teacher"]}: 차수 안 '+', '.join(map(str,conflict['hours']))+'번째 학점에서 동시 담당이 겹칩니다.\n'+'\n'.join(f'• {semester}학기 · {ref["caption"]} · {ref["room"]}실 · {ref["subject"]}\n  담당 배분: {ref["allocation"]}' for ref in conflict['refs']);result.append(conflict)
 return result

class MoveTeacherConflict(ValueError):
 def __init__(self,conflicts):
  self.conflicts=conflicts
  super().__init__('이동수업 교사 중복 '+str(len(conflicts))+'건\n\n'+'\n\n'.join(c['detail'] for c in conflicts))

class DiagnosticWindow(AdjustedStaffWindow):
 def __init__(self,test_mode=False):
  self._showing_move_conflicts=False;self._move_conflict_refs=set();super().__init__(test_mode=test_mode)
  self._original_issue_jump=self.legacy.jump_issue;self.legacy.issue_tree.itemDoubleClicked.disconnect();self.legacy.issue_tree.itemDoubleClicked.connect(self.jump_diagnostic_issue)
  self.legacy.issue_tree.currentItemChanged.connect(self.show_issue_detail)
  self._original_checked=self.legacy.checked;self.legacy.signals.checked.disconnect();self.legacy.signals.checked.connect(self.checked_with_input_errors)
 def build_moving(self):
  super().build_moving();self.pages[3].itemAt(0).widget().layout().addWidget(btn('교사 중복 확인',lambda:self.guarded(self.check_move_teachers)))
 def build_solver_pages(self):
  super().build_solver_pages();layout=self.legacy.pages[5];self.issue_detail=QTextBrowser();self.issue_detail.setPlaceholderText('문제를 선택하면 전체 원인과 수정 방법을 표시합니다.');self.issue_detail.setMinimumHeight(90);self.issue_detail.setMaximumHeight(145)
  layout.insertWidget(layout.indexOf(self.legacy.issue_tree)+1,self.issue_detail)
  row=QHBoxLayout();self.issue_location=QComboBox();self.issue_location.setMinimumWidth(160);row.addWidget(self.issue_location,1);self.issue_jump_button=btn('선택 위치로 이동',self.jump_selected_issue);row.addWidget(self.issue_jump_button);layout.insertLayout(layout.indexOf(self.issue_detail)+1,row);self.issue_jump_button.setEnabled(False)
  self.legacy.issue_tree.setColumnWidth(2,195)
 def checked_with_input_errors(self,generation,result,error):
  if self._showing_move_conflicts:self.legacy.check_busy=False;self.legacy.check_timer.stop();return
  self._original_checked(generation,result,error)
 def restore_active(self):
  self._showing_move_conflicts=False;self._move_conflict_refs=set();super().restore_active()
  if hasattr(self,'issue_detail'):
   self.legacy.issues=[i for i in getattr(self.legacy,'issues',[]) if not i.get('move_refs')];self.legacy.update_issues();self.issue_detail.clear();self.issue_location.clear();self.issue_jump_button.setEnabled(False)
 def prepare_locked(self):
  result=super().prepare_locked();self._showing_move_conflicts=False;self._move_conflict_refs=set();return result
 def error(self,error):
  if isinstance(error,MoveTeacherConflict):self.present_move_conflicts(error.conflicts);return
  super().error(error)
 def check_move_teachers(self):
  self.setFocus(Qt.OtherFocusReason);validate_moves(self.term)
  self._showing_move_conflicts=False;self._move_conflict_refs=set();self.legacy.issues=[i for i in getattr(self.legacy,'issues',[]) if not i.get('move_refs')];self.legacy.update_issues();self.fill_moves();self.status.setText('이동수업 교사 중복이 없습니다. 전체 사전점검에서 나머지 입력도 확인하세요.')
 def present_move_conflicts(self,conflicts):
  self._showing_move_conflicts=True;self.legacy.check_timer.stop();self.legacy.__dict__.pop('pending_run',None);self.legacy.analysis_generation=-1;self.legacy.report_path=None;self.legacy.core_box.clear()
  self._move_conflict_refs={(r['wave_id'],r['section_id']) for c in conflicts for r in c['refs']};issues=[]
  for conflict in conflicts:
   refs=conflict['refs'];first=refs[0];issue=backend().issue('치명적','이동수업 교사 중복',conflict['detail'],'moving','4. 이동수업',f'{first["grade"]}학년 · {first["room"]}실','아래 위치 목록에서 분반을 고르고 [선택 위치로 이동]을 누르세요. 교사를 바꾸거나 담당 시수의 순서를 조정해 겹친 학점을 해소하세요. 복수 교사의 시수는 입력 순서대로 1번째 학점부터 이어집니다.');issue['move_refs']=copy.deepcopy(refs);issues.append(issue)
  self.legacy.issues=issues;self.legacy.level_filter.setCurrentIndex(0);self.legacy.search.clear();self.legacy.update_issues();self.nav.setCurrentRow(4);self.solver_mode.setCurrentIndex(0)
  if self.legacy.issue_tree.topLevelItemCount():self.legacy.issue_tree.setCurrentItem(self.legacy.issue_tree.topLevelItem(0).child(0))
  self.status.setText(f'이동수업 교사 중복 {len(conflicts)}건: 원인과 겹친 분반을 아래 목록에 표시했습니다. 위치를 선택하면 해당 과목 칸으로 이동합니다.')
 def show_issue_detail(self,current,previous=None):
  issue=current.data(0,Qt.UserRole) if current else None;self.issue_location.clear();self.issue_jump_button.setEnabled(bool(issue))
  if not issue:self.issue_detail.clear();return
  self.issue_detail.setPlainText(issue['detail']+'\n\n수정 방법: '+issue.get('fix','관련 입력을 확인하세요.'))
  if issue.get('move_refs'):
   for ref in issue['move_refs']:self.issue_location.addItem(f'{ref["caption"]} · {ref["room"]}실 · {ref["subject"]}',ref)
  else:self.issue_location.addItem(f'{issue.get("sheet","")} {issue.get("cell","")}',None)
 def jump_selected_issue(self):
  current=self.legacy.issue_tree.currentItem()
  if current:self.jump_diagnostic_issue(current,0)
 def jump_diagnostic_issue(self,item,column=0):
  issue=item.data(0,Qt.UserRole)
  if not issue:return
  if issue.get('move_refs'):
   ref=self.issue_location.currentData() if self.legacy.issue_tree.currentItem() is item else None
   if not ref or ref not in issue['move_refs']:ref=issue['move_refs'][0]
   self.focus_move_section(ref);return
  self._original_issue_jump(item,column)
  if issue.get('book')=='t2' and issue.get('sheet') in self.legacy.subject_names():
   row,_=backend().coordinate_to_tuple(issue.get('cell') or 'A2');self.nav.setCurrentRow(2);self.reset_normal_filters()
   index=next((i for i,pair in enumerate(self.normal_refs) if pair==(issue['sheet'],row)),None)
   if index is not None:self.normal_grid.setCurrentCell(index,3);self.normal_grid.selectRow(index);self.normal_grid.scrollToItem(self.normal_grid.item(index,3))
  elif issue.get('book')=='t2' and issue.get('sheet')=='교사목록':
   row,_=backend().coordinate_to_tuple(issue.get('cell') or 'A2');name=str(self.legacy.subjects['교사목록'].cell(row,1).value or '');self.nav.setCurrentRow(1);self.school_tabs.setCurrentIndex(0)
   for i,teacher in enumerate(self.term['roster']):
    if teacher['name']==name:self.roster_grid.selectRow(i);self.roster_grid.scrollToItem(self.roster_grid.item(i,1));break
 def focus_move_section(self,ref):
  self.nav.setCurrentRow(3);self.move_tabs.setCurrentIndex(0);self.reset_move_filters();self.move_grade_filter.setCurrentIndex(self.move_grade_filter.findData(ref['grade']));self.move_wave_filter.setCurrentIndex(self.move_wave_filter.findData(ref['wave_id']))
  for r in range(self.wave_matrix.rowCount()):
   for c in range(self.wave_matrix.columnCount()):
    cell=self.wave_matrix.item(r,c)
    if cell and tuple(cell.data(Qt.UserRole) or ())==(ref['wave_id'],ref['section_id']):
     self.wave_matrix.setCurrentCell(r,c);self.wave_matrix.scrollToItem(cell);self.select_matrix_section(r,c);self.status.setText(f'수정 위치: {ref["caption"]} · {ref["room"]}실 · {ref["subject"]}. 과목 칸을 두 번 눌러 담당 교사·시수를 수정하세요.');return
 def apply_move_filter(self,*args):
  super().apply_move_filter(*args)
  for r in range(self.wave_matrix.rowCount()):
   for c in range(self.wave_matrix.columnCount()):
    cell=self.wave_matrix.item(r,c)
    if cell and tuple(cell.data(Qt.UserRole) or ()) in self._move_conflict_refs:cell.setBackground(QColor('#ffe0df'));cell.setToolTip(cell.toolTip()+'\n⚠ 교사 동시 담당 중복: 사전점검에서 겹친 학점을 확인하세요.')


# 일반수업·이동수업의 담당을 현재 학기 전체에서 함께 계산한다.
def allocation_normal_key(sheet,row,ws):
 return 'normal:'+sheet+':'+json.dumps([ws.cell(row,c).value for c in (1,5,3,2)],ensure_ascii=False,separators=(',',':'))

def teacher_allocation_summary(term,subjects,table=None):
 result={t['name']:dict(normal=0,moving=0,total=0,subjects=Counter()) for t in term['roster'] if t['name']}
 def add(name,kind,grade,subject,hours):
  try:h=float(hours)
  except (TypeError,ValueError):return
  if not name or not math.isfinite(h) or h<=0:return
  h=int(h) if h.is_integer() else h;rec=result.setdefault(name,dict(normal=0,moving=0,total=0,subjects=Counter()));rec[kind]+=h;rec['total']+=h;rec['subjects'][f'{grade}학년 {subject}']+=h
 for sheet in backend().subject_sheet_names(subjects):
  if sheet=='고정반수업':continue
  for row in subjects[sheet].iter_rows(min_row=2,values_only=True):
   if len(row)<6 or not row[2] or row[5]:continue
   for n in range(4):
    if len(row)>7+2*n:add(str(row[6+2*n] or '').strip(),'normal',row[0],row[2],row[7+2*n])
 for wave in term['waves']:
  for section in wave['sections']:
   for part in section.get('teachers',[]):add(str(part.get('teacher') or '').strip(),'normal' if section.get('fixed') else 'moving',wave['grade'],section['subject'],part.get('hours'))
 # 기존 .mandu에서 가져온 이동수업도 중복 없이 계산한다.
 if not term['waves'] and not term.get('detached_fixed') and '이동수업' in subjects:
  for row in subjects['이동수업'].iter_rows(min_row=2,values_only=True):
   if len(row)<5 or not row[2] or backend().is_meeting_code(str(row[2])):continue
   for name in row[4:]:add(str(name or '').strip(),'moving',row[0],str(row[2])+' 이동수업',row[1])
 return result

def all_assignment_jobs(term,subjects,table,source,keep_existing=False):
 E=backend();roster={t['name']:t for t in term['roster'] if t['name']}
 if len(roster)!=len(term['roster']):raise ValueError('학교·교사에서 모든 교사 이름을 중복 없이 등록하세요.')
 for name in roster:assert_registered(name,term['roster'])
 validate_moves(term,require_teachers=False);jobs=[];known=set();fixed=defaultdict(set)
 for sheet in E.subject_sheet_names(subjects):
  if sheet=='고정반수업':continue
  for row in range(2,subjects[sheet].max_row+1):
   ws=subjects[sheet];subject=str(ws.cell(row,3).value or '').strip()
   if not subject or ws.cell(row,6).value:continue
   g=integer(ws.cell(row,1).value,f'{sheet} {row}행 학년',1,3);home=integer(ws.cell(row,5).value,f'{sheet} {row}행 반',1,term['settings']['class_counts'][str(g)]);h=integer(ws.cell(row,4).value,f'{sheet} {row}행 학점',1,12);key=allocation_normal_key(sheet,row,ws);parts=[];known.add(subject)
   for n in range(4):
    name=str(ws.cell(row,7+n*2).value or '').strip();hours=ws.cell(row,8+n*2).value
    if name or hours not in (None,''):parts.append(dict(teacher=name,hours=hours))
   jobs.append(dict(kind='normal',sheet=sheet,row=row,key=key,grade=g,home=home,subject=subject,bucket=str(ws.cell(row,2).value or '분배 필요'),hours=h,parts=parts,label=f'{g}-{home} {subject}'))
 present={(j['grade'],j['subject']) for j in jobs}
 present.update((w['grade'],s['subject']) for w in term['waves'] for s in w['sections'])
 missing=[f'{s["grade"]}학년 {s["name"]}' for s in section_specs(term,source) if s['sections']>0 and (s['grade'],s['name']) not in present]
 if missing:raise ValueError('일반수업과 이동수업은 함께 배정합니다. 먼저 4. 이동수업에서 선택과목 표를 모두 준비하세요.\n아직 없는 과목: '+', '.join(missing[:12])+(' 외' if len(missing)>12 else ''))
 known.update(s['subject'] for w in term['waves'] for s in w['sections'])
 for row in table['Sheet1'].iter_rows(min_row=2):
  home=E.class_key(row[0].value)
  if not home:continue
  for cell in row[1:]:
   subject,teacher=E.parse_fixed_subject(str(cell.value or ''),known)
   if subject and teacher:fixed[home[0],home[1],subject].add(teacher)
 for wave in term['waves']:
  for section in wave['sections']:
   jobs.append(dict(kind='fixed' if section.get('fixed') else 'moving',wave_id=wave['id'],section_id=section['id'],sync=wave['sync'],key=section['id'],grade=wave['grade'],home=section.get('fixed'),subject=section['subject'],bucket=section['bucket'],hours=wave['hours'],parts=copy.deepcopy(section.get('teachers',[])),label=wave_caption(wave)+f' · {section["room"]}실 · '+section['subject']))
 for job in jobs:
  names=teachers_for(job['subject'],job['bucket'],term['roster'],term['extras'].get(job['key'],[]));forced=fixed[job['grade'],job['home'],job['subject']] if job['kind'] in ('normal','fixed') else set();job['keep']=bool(keep_existing and job['parts'])
  if len(forced)>1:job['keep']=True
  elif forced:names=[name for name in names if name in forced]
  job['names']=[name for name in names if name in roster]
  if job['keep']:
   total=0
   for part in job['parts']:
    assert_registered(part.get('teacher'),term['roster'])
    if part.get('teacher') not in job['names']:raise ValueError(job['label']+': 기존 담당이 해당 교과의 등록 교사가 아닙니다.')
    part['hours']=integer(part.get('hours'),job['label']+' 기존 담당 시수',1,job['hours']);total+=part['hours']
   if total!=job['hours'] or not forced<={p['teacher'] for p in job['parts']}:raise ValueError(job['label']+': 유지할 담당의 시수 또는 고정 교사를 먼저 확인하세요.')
  elif not job['names']:raise ValueError(job['label']+': 해당 교과의 등록 교사가 없습니다. 학교·교사 명단이나 다른 교과 추가를 확인하세요.')
 return jobs

def assignment_capacities(term,subjects,table,jobs=None):
 E=backend();settings=copy.deepcopy(term['settings']);settings['periods']={day:max(term['grade_periods'][str(g)][day] for g in (1,2,3)) for day in DAYS};E.apply_settings(E,settings,False);slots=[]
 for day in DAYS:
  for p in range(1,settings['periods'][day]+1):slots.append(dict(slot_id=len(slots),day=day,period=p))
 records=[dict(name=t['name'],department=dept_name(t['bucket']),childcare=t.get('childcare','없음'),childcare_days=t.get('childcare_days','')) for t in term['roster']];E.compute_childcare(E,settings,records,True,slots);ws=table['Sheet1'];rowmap={E.class_key(row[0].value):row for row in ws.iter_rows(min_row=2) if E.class_key(row[0].value)};colmap={E.slot_key(c.value):c.column for c in ws[1] if E.slot_key(c.value)};result={};meeting_staff=E.meeting_teacher_map(subjects);bans=list(table['배치금지'].iter_rows(min_row=2,values_only=True)) if '배치금지' in table else [];grades=defaultdict(set)
 if jobs is not None:
  for job in jobs:
   for name in job['names']:grades[name].add(job['grade'])
  if not term['waves']:
   for row in subjects['이동수업'].iter_rows(min_row=2,values_only=True):
    if len(row)>4 and row[0] in (1,2,3):
     for name in row[4:]:
      if name:grades[str(name)].add(int(row[0]))
 for teacher in term['roster']:
  name=teacher['name'];available=set()
  for slot in slots:
   if E.childcare_blocked(name,slot['slot_id']):continue
   day,p=slot['day'],slot['period']
   if any(m['day']==day and int(m['period'])==p and name in meeting_staff.get(m['code'],set()) for m in settings.get('meetings',[])):continue
   for g in (1,2,3):
    if jobs is not None and g not in grades[name]:continue
    if p>term['grade_periods'][str(g)][day] or f'{day}{p}' in settings.get('activities',{}).get(str(g),[]):continue
    can=False
    for c in range(1,settings['class_counts'][str(g)]+1):
     row=rowmap.get((g,c));col=colmap.get((day,p));text=str(row[col-1].value or '') if row and col else ''
     if E.is_block_label(text):continue
     if text and not E.is_ascii_move_code(text) and name in E.split_table_teacher_names(text):continue
     if any(len(b)>=4 and str(b[2])==day and str(b[3])==str(p) and name in E.split_table_teacher_names(b[0]) and E.ban_scope_matches(b[1],g,c) for b in bans):continue
     can=True;break
    if can:available.add((day,p));break
  result[name]=len(available)
 return result

def calculator_allocation_targets(term,source,jobs):
 allocations=copy.deepcopy(source.get('alloc') or {});active=source.get('active',-1);scenarios=source.get('scenarios') or []
 if isinstance(active,int) and 0<=active<len(scenarios):allocations.update(scenarios[active].get('alloc') or {})
 groups={}
 for job in jobs:
  courses=[c for c in term.get('courses',[]) if c['grade']==job['grade'] and c['name']==job['subject'] and c['semester']==term['settings']['semester']];candidates=[c for c in courses if str(c['id']) in allocations]
  if len(candidates)!=1:continue
  course=candidates[0];ident=str(course['id']);allocation=allocations[ident]
  if not isinstance(allocation,dict):raise ValueError(course['name']+': 시수 계산기의 분배 형식을 확인하세요.')
  parts=allocation.get('parts',allocation);unit=allocation.get('unit','반')
  if not isinstance(parts,dict) or unit not in ('반','시간'):raise ValueError(course['name']+': 분배 단위는 반 또는 시간이어야 합니다.')
  cleaned={}
  for bucket,value in parts.items():
   if bucket in ('unit','auto'):continue
   if not isinstance(value,(int,float)) or isinstance(value,bool) or not math.isfinite(value) or value<0:raise ValueError(course['name']+': '+str(bucket)+' 분배 값은 0 이상의 숫자여야 합니다.')
   if value:cleaned[bucket]=float(value)
  parts=cleaned
  if not parts:continue
  group=groups.setdefault(ident,dict(course=course,unit=unit,parts=parts,jobs=[]));group['jobs'].append(job);job['distribution_id']=ident;job['split_hours']=unit=='시간'
 for ident,group in groups.items():
  hours=sum(j['hours'] for j in group['jobs']);total=sum(group['parts'].values());units=hours/group['course']['hours'];coef=min(1,hours/total) if group['unit']=='시간' else hours/max(units,total);group['targets']={bucket:round(value*coef*100) for bucket,value in group['parts'].items()}
 return groups

def unified_teacher_assignment_plan(term,subjects,table,source,keep_existing=False,seed=None,seconds=8):
 jobs=all_assignment_jobs(term,subjects,table,source,keep_existing);distribution=calculator_allocation_targets(term,source,jobs);capacities=assignment_capacities(term,subjects,table,jobs);rng=random.Random(seed);model=cp.CpModel();loads=defaultdict(list);busy=defaultdict(list);preps=defaultdict(list);grade_use=defaultdict(list);cost=[];variables={};kept=0;distribution_terms=defaultdict(list)
 # 기존 형식의 이동수업은 이미 배정된 담당으로 계산한다.
 if not term['waves']:
  for name,record in teacher_allocation_summary(term,subjects,table).items():
   if record['moving']:loads[name].append(record['moving'])
 for index,job in enumerate(jobs):
  if job['keep']:
   kept+=1;offset=0
   for part in job['parts']:
    name,h=part['teacher'],part['hours'];loads[name].append(h);preps[name,job['grade'],job['subject']].append(1);grade_use[name,job['grade']].append(1)
    if job['kind']=='moving':
     for hour in range(offset,offset+h):busy[job['sync'],hour,name].append(1)
    offset+=h
   continue
  if job['kind'] in ('normal','fixed') and not job.get('split_hours'):
   vs=[]
   for name in job['names']:
    v=model.NewBoolVar(f'n{index}_{name}');variables[index,name]=v;vs.append(v);loads[name].append(job['hours']*v);preps[name,job['grade'],job['subject']].append(v);grade_use[name,job['grade']].append(v);cost.append(rng.randint(0,3)*v)
   model.AddExactlyOne(vs)
  else:
   for hour in range(job['hours']):
    vs=[]
    for name in job['names']:
     v=model.NewBoolVar(f'm{index}_{hour}_{name}');variables[index,hour,name]=v;vs.append(v);loads[name].append(v);cost.append(rng.randint(0,3)*v)
     if job['kind']=='moving':busy[job['sync'],hour,name].append(v)
    model.AddExactlyOne(vs)
   used_list=[]
   for name in job['names']:
    seq=[variables[index,hour,name] for hour in range(job['hours'])];used=model.NewBoolVar(f'u{index}_{name}');model.AddMaxEquality(used,seq);preps[name,job['grade'],job['subject']].append(used);grade_use[name,job['grade']].append(used);cost.append(60*used);starts=[seq[0]]
    used_list.append(used)
    for hour in range(1,job['hours']):
     start=model.NewBoolVar(f's{index}_{hour}_{name}');model.Add(start>=seq[hour]-seq[hour-1]);model.Add(start<=seq[hour]);model.Add(start<=1-seq[hour-1]);starts.append(start)
    model.Add(sum(starts)<=1)
   if job['kind'] in ('normal','fixed'):model.Add(sum(used_list)<=4)
 # 교과 공통·세부 분배가 겹쳐도 각 시간은 하나의 분배 몫으로만 계산한다.
 for index,job in enumerate(jobs):
  ident=job.get('distribution_id')
  if not ident:continue
  group=distribution[ident];buckets=list(group['targets']);hourly=job['kind']=='moving' or job.get('split_hours');units=range(job['hours']) if hourly else [None]
  for hour in units:
   tags=[];multiplier=1 if hourly else job['hours'];kept_multi=job['keep'] and hour is None and len({p['teacher'] for p in job['parts']})>1
   for bucket in buckets+[None]:
    names=set(teachers_for(job['subject'],bucket,term['roster'])) if bucket else set(job['names']);tag=model.NewBoolVar(f'dist_{index}_{hour}_{bucket}');tags.append(tag)
    if job['keep']:
     seq=[p['teacher'] for p in job['parts'] for _ in range(p['hours'])];actual=seq[hour] if hour is not None else seq[0];model.Add(tag<=int(not kept_multi and actual in names))
    else:
     options=[variables[index,hour,name] if hourly else variables[index,name] for name in job['names'] if name in names];model.Add(tag<=sum(options))
    if bucket:distribution_terms[ident,bucket].append(100*multiplier*tag)
   if kept_multi:
    for part in job['parts']:
     choices=[]
     for bucket in buckets+[None]:
      tag=model.NewBoolVar(f'dist_kept_{index}_{part["teacher"]}_{bucket}');choices.append(tag);valid=not bucket or part['teacher'] in teachers_for(job['subject'],bucket,term['roster']);model.Add(tag<=int(valid))
      if bucket:distribution_terms[ident,bucket].append(100*part['hours']*tag)
     model.AddExactlyOne(choices)
   else:model.AddExactlyOne(tags)
 distribution_dev={}
 for ident,group in distribution.items():
  maximum=sum(j['hours'] for j in group['jobs'])*100
  for bucket,target in group['targets'].items():
   dev=model.NewIntVar(0,max(maximum,target),f'dist_delta_{ident}_{bucket}');model.AddAbsEquality(dev,sum(distribution_terms[ident,bucket])-target);distribution_dev[ident,bucket]=dev;cost.append(100000*dev)
 assignment_window_limits(term,subjects,table,jobs,variables,model)
 for vs in busy.values():model.Add(sum(vs)<=1)
 targets={t['name']:integer(t.get('target') or 19,t['name']+' 권장 시수',1,60) for t in term['roster']};load_vars={}
 for name in targets:
  cap=capacities[name];load=model.NewIntVar(0,cap,'load_'+name);model.Add(load==sum(loads[name]));load_vars[name]=load;squared=model.NewIntVar(0,cap*cap,'sq_'+name);model.AddMultiplicationEquality(squared,[load,load]);cost.append(max(1,round(4000/(targets[name]**2)))*squared);excess=model.NewIntVar(0,cap,'over_'+name);model.AddMaxEquality(excess,[load-targets[name],0]);cost.append(300*excess)
 for key,vs in preps.items():
  use=model.NewBoolVar('prep_'+str(key));model.AddMaxEquality(use,vs);cost.append(30*use)
 for key,vs in grade_use.items():
  use=model.NewBoolVar('grade_'+str(key));model.AddMaxEquality(use,vs);cost.append(35*use)
 target_limit=model.NewBoolVar('use_teacher_targets');exact_distribution=model.NewBoolVar('use_exact_distribution')
 for name,load in load_vars.items():model.Add(load<=targets[name]).OnlyEnforceIf(target_limit)
 model.Add(sum(distribution_dev.values())==0).OnlyEnforceIf(exact_distribution);model.Minimize(sum(cost));solver=cp.CpSolver();solver.parameters.num_search_workers=1;solver.parameters.random_seed=rng.randrange(1,100000);solver.parameters.cp_model_presolve=False;target_relaxed=False
 # 권장 시수와 계산기 분배를 모두 맞추는 조합부터 찾는다. 안 되면 교과
 # 분배를 유지한 채 권장 시수만 완화하고, 마지막에만 분배 차이를 허용한다.
 for attempt,(limit,exact) in enumerate(((True,True),(False,True),(False,False))):
  model.ClearAssumptions();model.AddAssumptions([target_limit if limit else target_limit.Not(),exact_distribution if exact else exact_distribution.Not()]);solver.parameters.max_time_in_seconds=seconds if attempt==0 else min(seconds,4);status=solver.Solve(model)
  if status in (cp.FEASIBLE,cp.OPTIMAL):target_relaxed=not limit;break
 if status not in (cp.FEASIBLE,cp.OPTIMAL):
  old=teacher_allocation_summary(term,subjects,table);over=[f'{name} {r["total"]}시간 / 가능 {capacities.get(name,0)}칸' for name,r in old.items() if r['total']>capacities.get(name,0)];reason='교과별 교사 수·총 시수 또는 같은 차수의 동시 담당 조건을 만족하는 조합이 없습니다.' if status==cp.INFEASIBLE else '제한 시간 안에 전체 담당 조합을 찾지 못했습니다.'
  if keep_existing:reason+=' 기존 담당 유지 선택을 해제해 전체를 다시 배정하거나, 유지한 담당을 먼저 수정하세요.'
  raise ValueError('전체 수업 임의 배정을 적용하지 않았습니다. '+reason+('\n현재 초과: '+' / '.join(over) if over else ''))
 changes=[]
 for index,job in enumerate(jobs):
  if job['keep']:continue
  if job['kind'] in ('normal','fixed') and not job.get('split_hours'):parts=[dict(teacher=next(name for name in job['names'] if solver.Value(variables[index,name])),hours=job['hours'])]
  else:
   seq=[next(name for name in job['names'] if solver.Value(variables[index,hour,name])) for hour in range(job['hours'])];parts=[]
   for name in seq:
    if parts and parts[-1]['teacher']==name:parts[-1]['hours']+=1
    else:parts.append(dict(teacher=name,hours=1))
  changes.append(dict(job,teachers=parts))
 deviations=[];distribution_result=[]
 for (ident,bucket),dev in distribution_dev.items():
  group=distribution[ident];actual=solver.Value(sum(distribution_terms[ident,bucket]));target=group['targets'][bucket];distribution_result.append(dict(grade=group['course']['grade'],subject=group['course']['name'],bucket=bucket,target=target/100,actual=actual/100))
  if solver.Value(dev):deviations.append(f'{group["course"]["grade"]}학년 {group["course"]["name"]} · {bucket}: 계산기 {target/100:g}시간 → 배정 {actual/100:g}시간')
 return dict(changes=changes,kept=kept,issues=deviations,distribution=distribution_result,loads={name:solver.Value(v) for name,v in load_vars.items()},capacities=capacities,target_relaxed=target_relaxed,status=solver.StatusName(status),normal_count=sum(j['kind'] in ('normal','fixed') for j in jobs),moving_count=sum(j['kind']=='moving' for j in jobs))

class UnifiedAssignmentWindow(DiagnosticWindow):
 def __init__(self,test_mode=False):
  self._assignment_keep=False;self._assignment_checks=[];self._assignment_undo_buttons=[];self._assignment_snapshot=None;self._applying_assignment=False;super().__init__(test_mode=test_mode);self.roster_stat_timer=QTimer(self);self.roster_stat_timer.setSingleShot(True);self.roster_stat_timer.timeout.connect(self.update_roster_allocation);self.update_roster_allocation()
 def build_school(self):
  super().build_school();grid=self.roster_grid;grid.setColumnCount(10);grid.setHorizontalHeaderLabels(['교과','교사 이름','권장 시수','육아시간','육아 요일','다른 학기 연결','비고','현재 시수','일반 / 이동','담당 과목 · 학년별 시수'])
  for col,width in ((0,135),(1,110),(2,70),(7,75),(8,95),(9,285)):grid.setColumnWidth(col,width)
  header=grid.horizontalHeader()
  for visual,logical in enumerate((0,1,7,2,8,9,3,4,5,6)):header.moveSection(header.visualIndex(logical),visual)
  note=QLabel('현재 시수는 일반수업과 이동수업의 합계입니다. 담당 과목·학년·시수는 배정 내용을 수정하면 함께 갱신됩니다.');note.setWordWrap(True);self.school_tabs.widget(0).layout().addWidget(note)
 def _unified_controls(self,page,old_text):
  flow=self.pages[page].itemAt(0).widget().layout()
  for b in self.pages[page].parentWidget().findChildren(QPushButton):
   if b.text()==old_text:b.setText('전체 수업 교사 임의 배정');b.setToolTip('현재 학기의 일반수업과 이동수업을 필터와 관계없이 함께 다시 배정합니다. 기본값은 전체 담당 재배정이며, 기존 담당 유지 선택 시 빈칸만 배정합니다.')
  keep=QCheckBox('기존 담당 유지 · 빈칸만');keep.setToolTip('해제하면 수동 입력을 포함한 현재 담당을 다시 배정합니다. 고정 배치표에서 지정한 담당은 지킵니다.');keep.toggled.connect(self.set_assignment_keep);self._assignment_checks.append(keep);flow.addWidget(keep);undo=btn('임의 배정 되돌리기',self.undo_teacher_assignment);undo.setEnabled(False);undo.setToolTip('다른 내용을 수정하기 전까지 직전 임의 배정을 되돌립니다.');self._assignment_undo_buttons.append(undo);flow.addWidget(undo)
 def build_normal(self):super().build_normal();self._unified_controls(2,'빈 수업 교과 교사 임의 배정')
 def build_moving(self):super().build_moving();self._unified_controls(3,'빈 분반 교과 교사 임의 배정')
 def set_assignment_keep(self,value):
  self._assignment_keep=bool(value)
  for check in self._assignment_checks:check.blockSignals(True);check.setChecked(self._assignment_keep);check.blockSignals(False)
 def mark(self):
  super().mark()
  if hasattr(self,'roster_stat_timer'):self.roster_stat_timer.start(80)
  if not self._applying_assignment:
   self._assignment_snapshot=None
   for b in self._assignment_undo_buttons:b.setEnabled(False)
 def fill_roster(self):super().fill_roster();self.update_roster_allocation()
 def fill_normal(self):super().fill_normal();self.update_roster_allocation()
 def fill_moves(self):super().fill_moves();self.update_roster_allocation()
 def roster_changed(self,cell):
  if cell.column()<7:super().roster_changed(cell)
 def update_roster_allocation(self):
  if not hasattr(self,'roster_grid') or not hasattr(self,'legacy') or self.roster_grid.columnCount()<10:return
  summary=teacher_allocation_summary(self.term,self.legacy.subjects,self.legacy.table);grid=self.roster_grid;blocked=grid.blockSignals(True)
  try:
   for row,teacher in enumerate(self.term['roster']):
    if row>=grid.rowCount():break
    rec=summary.get(teacher['name'],dict(normal=0,moving=0,total=0,subjects={}));text='\n'.join(f'{subject} {h}시간' for subject,h in sorted(rec['subjects'].items()));values={7:rec['total'],8:f'{rec["normal"]} / {rec["moving"]}',9:text or '배정 전'}
    for col,value in values.items():
     cell=item(value,False);cell.setToolTip(text or '배정된 수업이 없습니다.');grid.setItem(row,col,cell)
    grid.setRowHeight(row,max(36,min(100,16*len(rec['subjects'])+12)))
    if rec['total']>(teacher.get('target') or 19):grid.item(row,7).setForeground(QColor('#a04c15'))
  finally:grid.blockSignals(blocked)
  total=sum(r['total'] for r in summary.values());self.roster_count.setText(f'{self.semester}학기 교사 {len(self.term["roster"])}명 · 배정 {total}시간 (일반 {sum(r["normal"] for r in summary.values())} / 이동 {sum(r["moving"] for r in summary.values())})')
 def assign_teachers(self,kind=None,seed=None):
  if self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning:raise ValueError('편성을 중단한 뒤 교사를 배정하세요.')
  self.setFocus(Qt.OtherFocusReason);self.stash();self.legacy.check_timer.stop();self.status.setText('현재 학기의 일반수업·이동수업 전체를 함께 배정합니다. 교사별 총 시수와 동시 담당을 계산 중입니다.');QApplication.processEvents();QApplication.setOverrideCursor(Qt.WaitCursor)
  try:
   with ENGINE_LOCK:plan=unified_teacher_assignment_plan(self.term,self.legacy.subjects,self.legacy.table,self.annual.get('sisu_source',{}),self._assignment_keep,seed)
  finally:QApplication.restoreOverrideCursor()
  backup=copy.deepcopy(self.term);self._applying_assignment=True
  try:
   for change in plan['changes']:
    if change['kind']=='normal':
     ws=self.legacy.subjects[change['sheet']];row=change['row']
     for c in range(7,15):ws.cell(row,c).value=None
     for n,part in enumerate(change['teachers']):ws.cell(row,7+n*2,part['teacher']);ws.cell(row,8+n*2,part['hours'])
    else:
     wave=next(w for w in self.term['waves'] if w['id']==change['wave_id']);section=next(s for s in wave['sections'] if s['id']==change['section_id']);section['teachers']=change['teachers']
   if any(c['kind'] in ('moving','fixed') for c in plan['changes']):self.term['moves_dirty']=True;self.term['assignment_needs_seed']=True
   self._showing_move_conflicts=False;self._move_conflict_refs=set();self.fill_normal();self.fill_moves();self.stash();self.mark();self._assignment_snapshot=backup
   for b in self._assignment_undo_buttons:b.setEnabled(True)
  finally:self._applying_assignment=False
  self.last_teacher_assignment=plan;self.update_roster_allocation();self.status.setText(f'{self.semester}학기 전체 임의 배정 완료: 일반 {plan["normal_count"]}개 · 이동 분반 {plan["moving_count"]}개 · 기존 담당 유지 {plan["kept"]}개 · 계산기 분배 차이 {len(plan["issues"])}건. 학교·교사에서 합산 시수를 확인한 뒤 사전점검을 실행하세요.')
  if plan['issues'] and not self.test_mode:QMessageBox.information(self,'계산기 분배와 다른 부분','교사 정원·동시 담당·시수 조건을 지키며 배정한 결과입니다. 다음 분배는 계산기와 차이가 있어 확인하세요.\n\n'+'\n'.join(plan['issues'][:20]))
  return plan
 def undo_teacher_assignment(self):
  if self._assignment_snapshot is None:return
  previous=self._assignment_snapshot;self._assignment_snapshot=None;self.annual['terms'][str(self.semester)]=previous;self.restore_active();self.mark();self.status.setText('직전 전체 임의 배정을 되돌렸습니다.')
 def prepare_locked(self):
  if self.term.get('assignment_needs_seed'):
   E=backend();known={(o['grade'],o['code']) for o in read_json_sheet(self.legacy.table,'연간이동구조',{}).get('occurrences',[])}
   for row in self.legacy.table['Sheet1'].iter_rows(min_row=2):
    home=E.class_key(row[0].value)
    if home:
     for cell in row[1:]:
      if (home[0],str(cell.value or '')) in known:cell.value=None
   self.term['moves_dirty']=True
  result=super().prepare_locked();self.term.pop('assignment_needs_seed',None);self.stash();return result

# 고정반은 이동 차수의 시간 연결에서 분리한 본반 수업이다.
def effective_moving_waves(waves):
 result=[]
 for wave in waves:
  fixed={int(s['fixed']) for s in wave['sections'] if s.get('fixed')};sections=[copy.deepcopy(s) for s in wave['sections'] if not s.get('fixed')];participants=[c for c in wave['participants'] if c not in fixed]
  if sections and participants:
   view=copy.deepcopy(wave);view['sections']=sections;view['participants']=participants;result.append(view)
 return result

def configure_fixed_home(term,wave_id,section_id,home):
 proposed=copy.deepcopy(term);wave=next(w for w in proposed['waves'] if w['id']==wave_id);section=next(s for s in wave['sections'] if s['id']==section_id);home=integer(home,'고정반',0,proposed['settings']['class_counts'][str(wave['grade'])]);original=wave.setdefault('fixed_original_allowed',{s['id']:list(s.get('allowed',wave['participants'])) for s in wave['sections']});original_rooms=wave.setdefault('fixed_original_rooms',{s['id']:s['room'] for s in wave['sections']})
 if home and home not in wave['participants']:raise ValueError('이 차수에 참여하는 본반을 선택하세요.')
 if home and any(s['id']!=section_id and s.get('fixed')==home for s in wave['sections']):raise ValueError('그 반은 이미 이 차수에서 다른 고정 수업을 듣습니다.')
 if home:
  if home not in original.get(section_id,wave['participants']):raise ValueError('이 분반의 대상 반이 아닙니다.')
  students=[s for s in proposed.get('students',[]) if int(s['grade'])==wave['grade'] and int(s['home'])==home]
  if any(s.get('assignments',{}).get(wave_id)!=section_id for s in students):raise ValueError(f'{wave["grade"]}-{home} 학생 전원이 이 분반에 배정된 경우에만 고정반으로 분리할 수 있습니다. 학생이 섞인 선택 분반은 고정반이 아닙니다.')
 section['fixed']=home or None;fixed={s['fixed'] for s in wave['sections'] if s.get('fixed')}
 for sec in wave['sections']:sec['room']=original_rooms.get(sec['id'],sec['room'])
 for sec in wave['sections']:
  if not sec.get('fixed'):continue
  oldroom=sec['room'];occupant=next((s for s in wave['sections'] if s is not sec and s['room']==sec['fixed']),None)
  if occupant:occupant['room']=oldroom
  sec['room']=sec['fixed']
 for sec in wave['sections']:
  sec['allowed']=[sec['fixed']] if sec.get('fixed') else [c for c in original.get(sec['id'],wave['participants']) if c not in fixed]
  if not sec['allowed']:raise ValueError('고정반을 제외하면 학생이 참여할 수 없는 이동 분반이 남습니다. 분반 구성을 먼저 확인하세요.')
 proposed['moves_dirty']=True;proposed['assignment_needs_seed']=True;proposed['fixed_home_schema']=1;return proposed

_fixed_base_validate_moves=validate_moves
def validate_moves(term,require_teachers=True):
 for wave in term['waves']:
  homes={s['fixed']:s for s in wave['sections'] if s.get('fixed')}
  if len(homes)!=sum(bool(s.get('fixed')) for s in wave['sections']):raise ValueError(wave_caption(wave)+': 같은 본반에 고정 수업이 중복됩니다.')
  for student in term.get('students',[]):
   if int(student['grade'])==wave['grade'] and int(student['home']) in homes and student.get('assignments',{}).get(wave['id'])!=homes[int(student['home'])]['id']:raise ValueError(student['name']+': 고정반 학생은 전원 본반 수업에 배정되어야 합니다.')
 return _fixed_base_validate_moves(term,require_teachers)

_fixed_base_moving_conflicts=moving_teacher_conflicts
def moving_teacher_conflicts(term):return _fixed_base_moving_conflicts(dict(term,waves=effective_moving_waves(term['waves'])))

_fixed_base_compile_moves=compile_moves
def compile_moves(term,table,subjects):
 validate_moves(term);E=backend()
 if '고정반수업' in subjects:subjects.remove(subjects['고정반수업'])
 fixed=[(wave,section) for wave in term['waves'] for section in wave['sections'] if section.get('fixed')]
 if fixed:
  ws=subjects.create_sheet('고정반수업');ws.append(['학년','교과','과목','학점','반','이동수업']+[x for n in range(1,5) for x in (f'교사{n}',f'시수{n}')])
  for wave,section in fixed:
   parts=section['teachers']
   if len(parts)>4:raise ValueError(section['subject']+': 고정반 담당은 최대 4명으로 나누세요.')
   values=[wave['grade'],section['bucket'],section['subject'],wave['hours'],section['fixed'],None]
   for n in range(4):part=parts[n] if n<len(parts) else {};values.extend([part.get('teacher'),part.get('hours')])
   ws.append(values)
  E.style_sheet(ws)
 effective=dict(term,waves=effective_moving_waves(term['waves']),students=[]);return _fixed_base_compile_moves(effective,table,subjects)

_fixed_populate_matrix=populate_wave_matrix
def populate_wave_matrix(grid,waves):return _fixed_populate_matrix(grid,effective_moving_waves(waves))
_fixed_populate_distribution=populate_subject_distribution
def populate_subject_distribution(grid,waves):return _fixed_populate_distribution(grid,effective_moving_waves(waves))

class FixedHomeWindow(UnifiedAssignmentWindow):
 def restore_active(self):
  # 이전 파일에서 명시한 고정반도 시간 연결에서 분리한다. 참여 반 입력은 보존한다.
  fixed=[(w['id'],s['id'],s['fixed']) for w in self.term['waves'] for s in w['sections'] if s.get('fixed')]
  if fixed and not self.term.get('fixed_home_schema'):
   for wid,sid,home in fixed:self.annual['terms'][str(self.semester)]=configure_fixed_home(self.term,wid,sid,home)
  super().restore_active()
 def build_moving(self):
  super().build_moving()
  for b in self.pages[3].parentWidget().findChildren(QPushButton):
   if b.text()=='심플 표 반·고정반':b.setText('선택 분반을 고정반으로 분리');b.setToolTip('본반 전원이 이 분반을 수강할 때 이동 차수에서 떼어 일반수업처럼 배치합니다.')
  for label in self.pages[3].parentWidget().findChildren(QLabel):
   if label.text().startswith('가져온 표는 차수 구성을 유지합니다.'):
    label.setText('본반 학생 전원이 듣는 분반은 고정반으로 분리합니다. 분리한 반과 수업은 이동 차수의 시간 연결에서 빠지며, 별도 시간에 편성합니다.')
  panel=QWidget();layout=QVBoxLayout(panel);note=QLabel('아래 수업은 이동 차수와 다른 시간에 배치합니다. 본반 학생 전원이 본반에서 듣습니다. 담당 교사·시수는 행을 두 번 눌러 입력합니다.');note.setWordWrap(True);layout.addWidget(note);self.fixed_home_grid=table(['학년','본반','과목','학점','담당 교사 · 시수','분리한 차수'],[60,65,190,65,230,280]);layout.addWidget(self.fixed_home_grid,1);layout.addWidget(btn('선택 고정반을 이동 차수에 다시 연결',lambda:self.guarded(self.unfix_selected_home)));self.move_tabs.addTab(panel,'고정반 · 독립 배치');self.fixed_home_grid.cellDoubleClicked.connect(lambda r,c:self.guarded(lambda:self.edit_fixed_home_teachers(r)))
 def fill_normal(self):
  if not hasattr(self,'legacy'):return super().fill_normal()
  original=self.legacy.subject_names;self.legacy.subject_names=lambda:[name for name in original() if name!='고정반수업']
  try:return super().fill_normal()
  finally:self.legacy.subject_names=original
 def apply_move_filter(self,*args):
  super().apply_move_filter(*args)
  if not hasattr(self,'fixed_home_grid'):return
  grid=self.fixed_home_grid;self.fixed_home_refs=[(w,s) for w in getattr(self,'visible_waves',[]) for s in w['sections'] if s.get('fixed')];grid.setRowCount(len(self.fixed_home_refs))
  for row,(wave,section) in enumerate(self.fixed_home_refs):
   text=' + '.join(f'{p["teacher"]} {p["hours"]}시간' for p in section['teachers']) or '교사 배정 전'
   for col,value in enumerate((wave['grade'],section['fixed'],section['subject'],wave['hours'],text,wave_caption(wave))):grid.setItem(row,col,item(value,False))
  effective=effective_moving_waves(getattr(self,'visible_waves',[]));self.move_summary.setText(f'{self.semester}학기 · 이동 {len(effective)}차수 / {sum(len(w["sections"]) for w in effective)}분반 · 고정반 독립 수업 {len(self.fixed_home_refs)}개 · 학생 연결 {len(self.term["students"])}명')
 def _matrix_ref(self,row,column):
  cell=self.wave_matrix.item(row,column);ref=cell.data(Qt.UserRole) if cell else None
  if not ref:return None
  return next(((w,s) for w in self.term['waves'] for s in w['sections'] if (w['id'],s['id'])==tuple(ref)),None)
 def _resize_wave_rows(self):
  if not hasattr(self,'wave_matrix'):return
  for r,wave in enumerate(effective_moving_waves(getattr(self,'visible_waves',[]))):self.wave_matrix.setRowHeight(r,min(156,max(86,36+20*max((len(s.get('teachers',[])) for s in wave['sections']),default=1))))
 def edit_wave(self):
  ref=self._matrix_ref(self.wave_matrix.currentRow(),self.wave_matrix.currentColumn())
  if not ref:raise ValueError('고정반으로 분리할 과목 칸을 먼저 선택하세요.')
  wave,section=ref;used={s['fixed'] for s in wave['sections'] if s.get('fixed')};homes=[c for c in wave['participants'] if c not in used and c in section.get('allowed',wave['participants'])]
  if not homes:raise ValueError('이 분반을 본반 전원이 수강할 수 있는 반이 없습니다.')
  dialog=QDialog(self);dialog.setWindowTitle('본반 수업으로 분리');layout=QVBoxLayout(dialog);note=QLabel(section['subject']+'을 본반 학생 전원이 듣는 반을 선택하세요.\n이 수업과 해당 반은 이동 차수의 시간 연결에서 빠집니다. 그 시간에는 다른 일반수업을 넣을 수 있습니다.');note.setWordWrap(True);layout.addWidget(note);box=QComboBox()
  for home in homes:box.addItem(f'{wave["grade"]}학년 {home}반',home)
  layout.addWidget(box);buttons=QDialogButtonBox(QDialogButtonBox.Apply|QDialogButtonBox.Cancel);buttons.button(QDialogButtonBox.Apply).setText('고정반으로 분리');buttons.button(QDialogButtonBox.Apply).clicked.connect(dialog.accept);buttons.rejected.connect(dialog.reject);layout.addWidget(buttons);dialog.resize(510,190)
  if dialog.exec():self.set_fixed_home(wave['id'],section['id'],box.currentData())
 def set_fixed_home(self,wave_id,section_id,home):
  self.annual['terms'][str(self.semester)]=configure_fixed_home(self.term,wave_id,section_id,home);self.fill_normal();self.fill_moves();self.mark();self.move_tabs.setCurrentIndex(2);self.status.setText('고정반을 이동 차수에서 분리했습니다. 일반수업과 함께 다른 시간에 배치합니다.')
 def unfix_selected_home(self):
  row=self.fixed_home_grid.currentRow()
  if row<0:raise ValueError('다시 연결할 고정반 수업을 선택하세요.')
  wave,section=self.fixed_home_refs[row];self.set_fixed_home(wave['id'],section['id'],0);self.move_tabs.setCurrentIndex(0);self.status.setText('고정반을 원래 이동 차수에 다시 연결했습니다.')
 def edit_fixed_home_teachers(self,row):
  if 0<=row<len(self.fixed_home_refs):self.edit_section_teachers(*self.fixed_home_refs[row])



# 이동수업 우선 편성: 담당과 차수 구성은 불변, 다음 이동 후보는 완성 결과의 개선용이다.
STAGED_DEFAULTS=dict(rounds=3,move_seconds=45,samples=2,cap=18,gap_weight=4,raise_points=25,seed=2027)
VIRTUAL_PREFIX='__만두가상__'

_base_backend_staged=backend
def backend():
 global LEGACY_SOURCE
 if T is None:
  source=zlib.decompress(base64.b85decode(LEGACY_SOURCE)).decode()
  marker='    # === 소프트 제약을 위한 보조 구조 ==='
  assert marker in source
  source=source.replace(marker,'    inject_virtual_teachers(model,x,puzzle_by_teacher,puzzle_slots,teacher_slot_to_puzzles,slot_infos,move_y,move_plan)\n\n'+marker,1)
  marker='    # ========================================================\n    # 다단계 탐색'
  assert marker in source
  source=source.replace(marker,'    if globals().get("MODEL_BUILD_ONLY",False):\n        return model,x,penalty_analysis_meta\n\n'+marker,1)
  source=source.replace('    free_boost = FREE_TEACHER_BOOST.get(crit("free_teacher"), 1)','    move_teachers |= set((move_plan or {}).get("virtual_names",[]))\n    free_boost = FREE_TEACHER_BOOST.get(crit("free_teacher"), 1)',1)
  marker='    # === Objective: 전체 패널티 합 + 조정 가능성을 반영한 교사 공정성 ==='
  early='    if globals().get("MOVE_MODEL_ONLY",False):\n        raw={}\n        for teacher,terms in teacher_penalty_terms.items():\n            value=model.NewIntVar(0,100000000,"move_score_"+teacher)\n            model.Add(value==sum(terms))\n            raw[teacher]=value\n        return model,x,dict(move_y=move_y,teacher_original_penalty_vars=raw)\n\n'
  assert marker in source;source=source.replace(marker,early+marker,1)
  LEGACY_SOURCE=base64.b85encode(zlib.compress(source.encode())).decode()
 E=_base_backend_staged();E.inject_virtual_teachers=inject_virtual_teachers
 return E

def staged_config(book):
 cfg=dict(STAGED_DEFAULTS);cfg.update(read_json_sheet(book,'단계편성설정',{}))
 for k,lo,hi in [('rounds',1,8),('move_seconds',1,300),('samples',1,4),('cap',18,18),('gap_weight',1,20),('raise_points',1,1000),('seed',0,2147480000)]:cfg[k]=integer(cfg[k],k,lo,hi)
 return cfg

def solver_time_budget(settings,cfg,preset,fields=None,has_moving=True):
 # 탐색 제한의 합계다. 모델 생성·검증·엑셀 저장의 벽시계 시간은 포함하지 않는다.
 fields=dict(fields or {})
 if preset==0:short,runs,long=10,2,0
 elif preset in (1,2):short,runs,long=10,3,540 if preset==1 else 1740
 else:short,runs,long=max(3,int(fields.get('short_time',10))),max(1,int(fields.get('short_runs',3))),max(10,int(fields.get('long_time',540)))
 count=int(cfg['rounds']) if has_moving else 1;moving=int(cfg['move_seconds']) if has_moving else 0
 check=int(settings.get('feasibility_seconds',30));prepare=max(20,moving) if has_moving else 0;first=int(settings.get('first_seconds',60))
 per_round=moving+(3 if has_moving else 0)+first+5+short*runs+long
 return dict(rounds=count,moving=moving,prepare=prepare,check=check,first=first,short_total=short*runs,long=long,score=5,per_round=per_round,total=check+prepare+count*per_round)

def duration_text(seconds):
 seconds=max(0,int(seconds));minutes,seconds=divmod(seconds,60);hours,minutes=divmod(minutes,60)
 return (f'{hours}시간 ' if hours else '')+(f'{minutes}분 ' if minutes else '')+f'{seconds}초'

def stable_digest(value):return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,default=str).encode()).hexdigest()

MOVE_VIEW_COLORS=('DCEAF7','E2EFDA','FCE4D6','E9DFF3','FFF2CC','DDEBF7')

def make_class_credit_plan(term,calculator):
 """편제 과목과 선택군 학점을 기준으로 만든다. 교사 시수·분반 수를 학생 학점으로 합산하지 않는다."""
 counts=term['settings']['class_counts'];semester=term['settings']['semester'];homes={f'{g}-{c}':dict(common=[],common_known=False,choice=None,basis='기준 자료 없음') for g in (1,2,3) for c in range(1,counts[str(g)]+1)}
 for g in (1,2,3):
  courses=[c for c in term.get('courses',[]) if c['grade']==g and int(c.get('semester',semester))==semester];normal=[c for c in courses if not c['elective']];known=bool(normal) and all(c.get('mode') in ('학급수','학급수/2(올림)','학급수/2(내림)') for c in normal)
  blocks=[b for b in calculator.get('blocks',[]) if int(b['grade'])==g and int(b['sem'])==semester];choice=sum(float(b['credits']) for b in blocks) if blocks else None;basis='시수 계산기 편제·선택군'
  if choice is None:
   configured=[(json.loads(k),v) for k,v in term.get('simple_periods',{}).items() if json.loads(k)[0]==g];choice=sum(float(k[2])*float(v) for k,v in configured) if configured else 0 if courses and not any(c['elective'] for c in courses) else None;basis='편제·심플 차수 설정' if configured else '편제 일반과목' if choice==0 else '선택군 기준 자료 없음'
  if choice is not None and (not math.isfinite(choice) or not float(choice).is_integer()):choice=None;basis='주당 정수 시수로 대조할 선택군 기준 없음'
  for c in range(1,counts[str(g)]+1):homes[f'{g}-{c}'].update(common_known=known,choice=int(choice) if choice is not None else None,basis=basis)
  if known:
   for course in normal:
    mode=course['mode'];n=math.ceil(counts[str(g)]/2) if '올림' in mode else counts[str(g)]//2 if '내림' in mode else counts[str(g)];selected=range(counts[str(g)]-n+1,counts[str(g)]+1) if '내림' in mode else range(1,n+1)
    for c in selected:homes[f'{g}-{c}']['common'].append([course['name'],int(course['hours'])])
 return dict(schema=1,semester=semester,homes=homes,fixed_lesson_ids=[r['lesson_id'] for r in term.get('detached_fixed',[])],note='입력 학점을 주당 배치 시수와 대조합니다. 일반에는 교과표의 진로를 포함하며 창체 고정 칸은 별도입니다. 학생별 선택과목 학점은 학생 자료가 있어야 추가 검증할 수 있습니다.')

def class_credit_audit(table,subjects,result=None):
 E=backend();plan=read_json_sheet(table,'반별학점계획',{});settings=E.read_settings(table)[0];fixed_ids=set(plan.get('fixed_lesson_ids',[]));normal=Counter();fixed=Counter();moving=Counter();actual_normal=Counter();actual_moving=Counter();names=set();meta=read_json_sheet(table,'연간이동구조',{});occ=meta.get('occurrences',[]);index={(o['grade'],o['code']):o for o in occ};labels=movement_display_context(table)
 for sheet in E.subject_sheet_names(subjects):
  for row in list(subjects[sheet].values)[1:]:
   if len(row)<6 or not row[2] or row[5]:continue
   try:g=int(row[0]);c=int(row[4]);h=int(row[3])
   except (TypeError,ValueError):continue
   normal[g,c,str(row[2])]+=h;names.add(str(row[2]))
   if len(row)>14 and row[14] in fixed_ids:fixed[g,c,str(row[2])]+=h
 for o in occ:
  for c in o['participants']:moving[o['grade'],c,o['wave']]+=1
 if result is not None and '고정배치' in result:
  ws=result['고정배치'];cols={cell.column for cell in ws[1] if E.slot_key(cell.value)}
  for row in ws.iter_rows(min_row=2):
   home=E.class_key(row[0].value)
   if not home:continue
   for cell in row[1:]:
    if cell.column not in cols:continue
    text=str(cell.value or '');o=index.get((home[0],text))
    if o:actual_moving[*home,o['wave']]+=1
    else:
     subject,teacher=E.parse_fixed_subject(text,names)
     if subject:actual_normal[*home,subject]+=1
 rows=[];details=[];issues=[]
 for g in (1,2,3):
  for c in range(1,settings['class_counts'][str(g)]+1):
   home=f'{g}-{c}';target=plan.get('homes',{}).get(home,{});required=Counter()
   for name,h in target.get('common',[]):required[name]+=h
   declared={k[2]:v for k,v in normal.items() if k[:2]==(g,c)};detached={k[2]:v for k,v in fixed.items() if k[:2]==(g,c)};pn=sum(declared.values())-sum(detached.values());pm=sum(v for k,v in moving.items() if k[:2]==(g,c));pf=sum(detached.values());en=sum(required.values()) if target.get('common_known') else None;ec=target.get('choice');problems=[]
   if en is not None:
    for name in sorted(set(required)|set(declared)):
     value=declared.get(name,0)-detached.get(name,0)
     if value!=required[name]:problems.append(f'{name}: 편제 {required[name]}, 입력 {value}')
   if ec is not None and pf+pm!=ec:problems.append(f'선택 학점: 기준 {ec}, 고정반 전환 {pf}+이동 {pm}={pf+pm} (차이 {pf+pm-ec:+d})')
   an=am=None
   if result is not None:
    af=sum(min(v,actual_normal[g,c,name]) for name,v in detached.items());an=sum(v for k,v in actual_normal.items() if k[:2]==(g,c))-af;am=sum(v for k,v in actual_moving.items() if k[:2]==(g,c))+af
    for name in sorted(set(declared)|{k[2] for k in actual_normal if k[:2]==(g,c)}):
     actual=actual_normal[g,c,name];expected=declared.get(name,0);details.append([home,'고정반 선택' if detached.get(name) else '일반',name,expected,actual,actual-expected,'일치' if actual==expected else '불일치'])
     if actual!=expected:problems.append(f'{name}: 입력 {expected}, 실제 {actual}')
    for wid in sorted({k[2] for k in moving if k[:2]==(g,c)}|{k[2] for k in actual_moving if k[:2]==(g,c)}):
     expected=moving[g,c,wid];actual=actual_moving[g,c,wid];title=next((o['title'] for o in labels.values() if o['wave']==wid),wid);details.append([home,'이동 선택',title,expected,actual,actual-expected,'일치' if actual==expected else '불일치'])
     if actual!=expected:problems.append(f'{title}: 예정 {expected}, 실제 {actual}')
   known=en is not None and ec is not None;total=en+ec if known else None;actual=an+am if result is not None else None;status='오류' if problems else '충족' if known and result is not None else '입력 충족' if known else '자료 부족'
   rows.append([home,en,ec,pn,pf+pm,an,am,total,actual,actual-total if actual is not None and total is not None else None,status]);
   if problems:issues.append(E.issue('치명적','반별 학점 불일치',home+': '+' / '.join(problems),'table','반별학점계획','','편제·본반 과목·이동 참여 반·고정반 전환을 확인하세요. 분반 교사 시수의 합계와 본반 학생 학점은 다릅니다.'))
 return dict(rows=rows,details=details,issues=issues,plan_available=bool(plan),note=plan.get('note','편제 기준이 없어 반별 학점 충족을 확정하지 않습니다.'))

def write_class_credit_audit(book,table,subjects):
 audit=class_credit_audit(table,subjects,book);ws=book.create_sheet('반별학점검증');ws.append([audit['note']]);ws.merge_cells('A1:K1');ws.row_dimensions[1].height=36;ws['A1'].alignment=Alignment(wrap_text=True,vertical='center');ws.append([]);ws.append(['학급','기준 일반','기준 선택','입력 일반','입력 선택','실제 일반','실제 선택','기준 합계','실제 합계','차이','판정'])
 for row in audit['rows']:ws.append(row)
 ws.freeze_panes='B4';ws.auto_filter.ref=f'A3:K{ws.max_row}'
 for col in 'ABCDEFGHIJK':ws.column_dimensions[col].width=13
 for cell in ws[3]:cell.fill=PatternFill('solid',fgColor='244A60');cell.font=Font(bold=True,color='FFFFFF')
 for row in ws.iter_rows(min_row=4):
  for cell in row:cell.alignment=Alignment(horizontal='center',vertical='center');cell.fill=PatternFill('solid',fgColor='FCE4D6' if row[-1].value=='오류' else 'FFF2CC' if row[-1].value=='자료 부족' else 'E2EFDA')
 detail=book.create_sheet('반별학점상세');detail.append(['학급','구분','과목·묶음','예정','실제','차이','판정'])
 for row in audit['details']:detail.append(row)
 backend().style_sheet(detail);detail.column_dimensions['C'].width=35
 if audit['issues'] and '최종검증' in book:book['최종검증']['A1']='최종 사용 판정: 부적합(반별 학점 불일치)';book['최종검증']['A3']='반별학점검증·반별학점상세 시트를 확인하세요.'
 elif any(r[-1]=='자료 부족' for r in audit['rows']) and '최종검증' in book:book['최종검증']['A1']='배치 검사 통과 · 반별 학점 기준 미확인';book['최종검증']['A3']='편제·선택군 기준이 없는 반은 학점 충족을 확정하지 않습니다. 반별학점검증 시트를 확인하세요.'
 return audit['issues']

def extra_result_targets(owner):
 owner.result_target.setMinimumWidth(180);owner.result_target.blockSignals(True);owner.result_target.clear();book=getattr(owner,'result_wb',None)
 if book is not None:
  if owner.result_type.currentText()=='이동배치':
   for name in book.sheetnames:
    if re.fullmatch(r'\d+학년_이동배치',name):owner.result_target.addItem(name.replace('_',' '),name)
  elif '반별학점검증' in book:owner.result_target.addItem('전체 반 · 기준/입력/실제','반별학점검증')
 owner.result_target.blockSignals(False);extra_result_preview(owner)

def extra_result_preview(owner):
 grid=owner.result_grid;book=getattr(owner,'result_wb',None);name=owner.result_target.currentData()
 if book is None or name not in book:grid.setRowCount(0);return
 ws=book[name];moving=owner.result_type.currentText()=='이동배치';header=4 if moving else 3;raw=list(ws.values);head=list(raw[header-1]);data=raw[header:]
 if moving:head=['시간','이동 차수','본반']+head[4:];data=[[f'{r[0]}{r[1]}',r[2],r[3]]+list(r[4:]) for r in data]
 grid.clear();grid.setRowCount(len(data));grid.setColumnCount(len(head));grid.setHorizontalHeaderLabels([str(v or '') for v in head]);grid.setVerticalHeaderLabels([str(i+1) for i in range(len(data))]);grid.setWordWrap(True);grid.setTextElideMode(Qt.ElideNone);grid.verticalHeader().setSectionResizeMode(QHeaderView.Fixed);grid.horizontalHeader().setMinimumSectionSize(70);grid.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
 for r,row in enumerate(data):
  grid.setRowHeight(r,78 if moving else 34)
  for c,value in enumerate(row):
   cell=item(value,False);cell.setTextAlignment(Qt.AlignCenter);source_col=c+2 if moving and c>=3 else c+2 if moving and c in (1,2) else c+1;source=ws.cell(header+r+1,source_col);rgb=source.fill.fgColor.rgb
   if source.fill.patternType=='solid' and isinstance(rgb,str):cell.setBackground(QColor('#'+rgb[-6:]))
   grid.setItem(r,c,cell)

def movement_display_context(table):
 meta=read_json_sheet(table,'연간이동구조',{});labels=meta.get('wave_labels',{});waves={};counts=Counter();result={}
 for o in meta.get('occurrences',[]):
  key=o['grade'],o['wave']
  if key not in waves:
   counts[o['grade']]+=1;index=counts[o['grade']];name=str(labels.get(o['wave'],'')).strip();name=re.sub(r'^\d+학년\s*','',name);name=re.sub(r'\s*·\s*\d+학점$','',name)
   if not name or len(name)>18 or '행~' in name:name=f'선택{index}'
   waves[key]=(name,MOVE_VIEW_COLORS[(index-1)%len(MOVE_VIEW_COLORS)])
  name,color=waves[key];result[o['grade'],o['code']]=dict(o,title=name,color=color)
 return result

def format_move_class_rows(rows,slots):
 context=getattr(backend(),'MOVE_DISPLAY_CONTEXT',{})
 for (grade,home),row in rows.items():
  for slot in slots:
   col=slot['col'];code=str(row[col] or '').split('(',1)[0].strip()
   if (grade,code) in context:row[col]=code
 return rows

def write_movement_views(book,table):
 from openpyxl.utils import get_column_letter
 E=backend();context=movement_display_context(table)
 if not context:return
 positions=occurrence_positions(table);meta=read_json_sheet(table,'연간이동구조',{});write_json_sheet(book,'연간이동구조',meta)
 if '교사시간표' in book:book['교사시간표']['A1']='교사'
 # 같은 묶음의 A/B/C 코드는 같은 색으로 표시한다.
 for name in ('반시간표','전체_반시간표','교사시간표','전체_교사시간표'):
  if name not in book:continue
  current_grade=None
  for row in book[name].iter_rows():
   home=E.class_key(str(row[0].value or '').removesuffix('반'))
   if home:current_grade=home[0]
   for cell in row[1:]:
    text=str(cell.value or '');match=re.search(r'\[([A-Z]+)\]',text)
    if not match:continue
    g=re.match(r'^(\d+)-\d+\s*\[',text);grade=int(g[1]) if g else current_grade;o=context.get((grade,match[1]))
    if o:cell.fill=PatternFill('solid',fgColor=o['color'])
 info=book.create_sheet('이동차수안내');info.append(['코드는 한 과목이 아니라 동시에 열리는 분반 묶음입니다. 교사 시간표의 3-1은 수업 교실을 뜻합니다.']);info.merge_cells('A1:H1');info.row_dimensions[1].height=32;info['A1'].alignment=Alignment(wrap_text=True,vertical='center');info.append([]);info.append(['학년','묶음','코드','요일','교시','참여 본반','사용 교실','동시 분반']);info.freeze_panes='F4'
 ordered=sorted(context.values(),key=lambda o:(o['grade'],DAYS.index(positions[o['id']][0]) if o['id'] in positions else 9,positions.get(o['id'],['',99])[1],o['code']))
 for o in ordered:
  day,period=positions.get(o['id'],['',None]);info.append([o['grade'],o['title'],o['code'],day,period,compact_homes(o['participants']),', '.join(f'{o["grade"]}-{s["room"]}' for s in o['sections']),len(o['sections'])])
  for cell in info[info.max_row]:cell.fill=PatternFill('solid',fgColor=o['color'])
 for col,width in zip('ABCDEFGH',(8,16,10,8,8,18,50,12)):info.column_dimensions[col].width=width
 E.style_sheet(info)
 for grade in sorted({o['grade'] for o in ordered}):
  items=[o for o in ordered if o['grade']==grade];rooms=sorted({int(s['room']) for o in items for s in o['sections']});ws=book.create_sheet(f'{grade}학년_이동배치');end=4+len(rooms);ws.append([f'{grade}학년 이동수업 · 교실별 과목과 담당']);ws.merge_cells(start_row=1,start_column=1,end_row=1,end_column=end);ws['A1'].font=Font(size=14,bold=True);ws.row_dimensions[1].height=25;ws.append(['같은 행은 동시에 수업합니다. NA·NB·NC처럼 같은 묶음의 코드는 같은 색입니다.']);ws.merge_cells(start_row=2,start_column=1,end_row=2,end_column=end);ws.row_dimensions[2].height=25;ws.append([]);ws.append(['요일','교시','이동 차수','참여 본반']+[f'{grade}-{room}' for room in rooms]);ws.freeze_panes='E5';ws.auto_filter.ref=f'A4:{get_column_letter(end)}{4+len(items)}'
  for o in items:
   sections={int(s['room']):s for s in o['sections']};day,period=positions.get(o['id'],['',None]);ws.append([day,period,f'{o["title"]} [{o["code"]}]',compact_homes(o['participants'])]+[f'{sections[room]["subject"]}\n{sections[room]["teacher"]}' if room in sections else '—' for room in rooms]);ws.row_dimensions[ws.max_row].height=66
   for cell in ws[ws.max_row]:cell.fill=PatternFill('solid',fgColor=o['color']);cell.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True);cell.font=Font(name='맑은 고딕',size=10);cell.border=Border(left=Side(style='thin',color='BCC6CF'),right=Side(style='thin',color='BCC6CF'),top=Side(style='thin',color='BCC6CF'),bottom=Side(style='thin',color='BCC6CF'))
  for cell in ws[4]:cell.fill=PatternFill('solid',fgColor='244A60');cell.font=Font(name='맑은 고딕',bold=True,color='FFFFFF');cell.alignment=Alignment(horizontal='center',vertical='center');ws.row_dimensions[4].height=25
  for col,width in zip('ABCD',(7,7,18,14)):ws.column_dimensions[col].width=width
  for col in range(5,end+1):ws.column_dimensions[get_column_letter(col)].width=16
  ws.sheet_view.showGridLines=False;ws.page_setup.orientation='landscape';ws.page_setup.paperSize=ws.PAPERSIZE_A4;ws.page_setup.fitToWidth=1;ws.page_setup.fitToHeight=0;ws.sheet_properties.pageSetUpPr.fitToPage=True;ws.print_title_rows='1:4'

def movement_seed_context(term,table,subjects):
 E=backend()
 return stable_digest(dict(moving=term['waves'],normal=teacher_allocation_summary(term,subjects),grade_periods=term['grade_periods'],settings=term['settings'],roster=term['roster'],table=[[v if not E.is_ascii_move_code(str(v or '')) else '' for v in row] for row in table['Sheet1'].values],locks=read_json_sheet(table,'차수잠금ID',{})))

def clear_normal_positions(table,subjects):
 """전체 새 편성용. 수업 위치만 해제하며 담당·금지·차수 잠금은 보존한다."""
 E=backend();d=E.load_inputs(table,E.copy_book(subjects),E);cells=[f['cell'] for f in E.FIXED_SUBJECT_CELLS]
 for address in cells:table['Sheet1'][address].value=None
 return len(cells)

def lesson_signature(subjects,table):
 E=backend();normal=[]
 for sheet in E.subject_sheet_names(subjects):
  for row in list(subjects[sheet].values)[1:]:
   if row[2] and not row[5]:normal.append(list(row[:14]))
 meta=read_json_sheet(table,'연간이동구조',{})
 return stable_digest(dict(normal=normal,moving=meta.get('occurrences',[])))

def occurrence_positions(table):
 E=backend();meta=read_json_sheet(table,'연간이동구조',{});ws=table['Sheet1'];cols={c.column:E.slot_key(c.value) for c in ws[1] if E.slot_key(c.value)};found={}
 for o in meta.get('occurrences',[]):
  places=set()
  for row in ws.iter_rows(min_row=2):
   home=E.class_key(row[0].value)
   if home and home[0]==o['grade'] and home[1] in o['participants']:
    places.update(cols[c.column] for c in row[1:] if c.column in cols and str(c.value or '')==o['code'])
  if len(places)==1:found[o['id']]=list(next(iter(places)))
 return found

def capture_move_locks(table):
 E=backend();locks=E.read_move_locks(table);positions=occurrence_positions(table);meta=read_json_sheet(table,'연간이동구조',{});saved=read_json_sheet(table,'차수잠금ID',{})
 current={o['id'] for o in meta.get('occurrences',[])};saved={key:v for key,v in saved.items() if key in current and (int(v['grade']),v['day'],int(v['period'])) in locks}
 for o in meta.get('occurrences',[]):
  where=positions.get(o['id'])
  if where and (o['grade'],where[0],where[1]) in locks:saved[o['id']]=dict(grade=o['grade'],day=where[0],period=where[1])
 write_json_sheet(table,'차수잠금ID',saved);return saved

_base_compile_staged=_fixed_base_compile_moves
def compile_moves(term,table,subjects):
 capture_move_locks(table)
 result=_base_compile_staged(term,table,subjects);meta=read_json_sheet(table,'연간이동구조',{});meta['wave_labels']={w['id']:w['label'] for w in term['waves']};write_json_sheet(table,'연간이동구조',meta);return result

_base_structure_staged=structured_move_plan
def structured_move_plan(d,grades):
 plan=_base_structure_staged(d,grades);E=backend();locks=read_json_sheet(d['wb'],'차수잠금ID',{});meta=read_json_sheet(d['wb'],'연간이동구조',{});occ={(o['grade'],o['code']):o for o in meta.get('occurrences',[])};at={(s['day'],s['period']):s['slot_id'] for s in d['slots']}
 for u in plan['units']:
  refs=[locks[occ[u['grade'],code]['id']] for code in u['codes'] if (u['grade'],code) in occ and occ[u['grade'],code]['id'] in locks]
  if refs:
   targets={at.get((r['day'],int(r['period']))) for r in refs};target=next(iter(targets)) if len(targets)==1 else None
   u['allowed']=[target] if target in u['allowed'] else [];u['locked']=True
   if not u['allowed']:plan['issues'].append(E.issue('치명적','이동 차수 잠금 충돌',str(sorted(u['codes']))+': 잠근 시간에 교사·반·교실·금지 조건을 충족하지 못합니다.'))
 plan['fatal']=any(i['level']=='치명적' for i in plan['issues']);return plan

# 임시 배치와 사용자 잠금은 분리한다. 재생성에서도 ID 잠금은 보존한다.
def seed_movements(term,table,subjects,seconds=20,cancel_event=None):
 E=backend();work=E.copy_book(table);capture_move_locks(work);meta=read_json_sheet(work,'연간이동구조',{});occ=meta.get('occurrences',[])
 if not occ:return
 block_rules=block_config(work);problems=block_input_issues(E.load_inputs(work,E.copy_book(subjects),E)) if block_rules['normal'] or block_rules['moving'] else []
 if problems:raise ValueError('블록타임 설정 확인\n'+'\n'.join(i['detail'] for i in problems[:20]))
 previous=occurrence_positions(work);locks=read_json_sheet(work,'차수잠금ID',{});user_locks=copy.deepcopy(locks);locks.update(partial_movement_locks(work));known={(o['grade'],o['code']) for o in occ};ws=work['Sheet1']
 for row in ws.iter_rows(min_row=2):
  home=E.class_key(row[0].value)
  if home:
   for cell in row[1:]:
    if (home[0],str(cell.value or '')) in known:cell.value=None
 d=E.load_inputs(work,E.copy_book(subjects),E);model=cp.CpModel();v={};classes=defaultdict(list);teachers=defaultdict(list);rooms=defaultdict(list);sync=defaultdict(list);days=defaultdict(list);rmap={E.class_key(row[0].value):row[0].row for row in ws.iter_rows(min_row=2)};facility=[defaultdict(list) for _ in E.FACILITY_RULES]
 fixedteacher=defaultdict(set);fixedclass={(fx['grade'],fx['cls'],fx['slot']) for fx in E.FIXED_SUBJECT_CELLS}
 for fx in E.FIXED_SUBJECT_CELLS:
  if fx.get('teacher'):fixedteacher[fx['teacher']].add(fx['slot'])
 for n,o in enumerate(occ):
  staff={s['teacher'] for s in o['sections']};lock=locks.get(o['id'])
  for i in d['slots']:
   sl=i['slot_id'];day,p=i['day'],i['period']
   if lock and (day,p)!=(lock['day'],int(lock['period'])):continue
   occupied=set(o['participants'])|{int(sec['room']) for sec in o['sections']}
   if any((o['grade'],home,sl) in fixedclass for home in occupied):continue
   if p>term['grade_periods'][str(o['grade'])][day] or any(d['blocked'][o['grade'],c,sl] for c in o['participants']) or any(E.childcare_blocked(t,sl) or d['busy'][t,sl] or sl in fixedteacher[t] for t in staff):continue
   if any(d['blocked'].get((o['grade'],int(sec['room']),sl),False) for sec in o['sections'] if int(sec['room'])<=term['settings']['class_counts'][str(o['grade'])] and (o['grade'],int(sec['room'])) in d['classes']):continue
   if any((t,o['grade'],c,sl) in E.TABLE_CLASS_TEACHER_BLOCKS for t in staff for c in o['participants']):continue
   var=model.NewBoolVar(f'seed{n}_{sl}');v[n,sl]=var
   for c in o['participants']:classes[o['grade'],c,sl].append(var)
   for t in staff:teachers[t,sl].append(var)
   for sec in o['sections']:rooms[o['grade'],int(sec['room']),sl].append(var)
   days[o['wave'],day].append(var)
   for k,rule in enumerate(E.FACILITY_RULES):
    count=sum(bool(E.facility_match_puzzle(rule,dict(grade=o['grade'],subject=sec['subject'],subject_group=canonical_subject_department(sec['bucket']),teacher=sec['teacher']))) for sec in o['sections'])
    if count:facility[k][sl].append(count*var)
  model.Add(sum(var for (nn,sl),var in v.items() if nn==n)==1);sync[o['sync']].append(n)
 apply_moving_block_constraints(model,v,moving_block_specs(work),d['slots'],d['settings'],term['grade_periods'])
 for group in (classes,teachers,rooms):
  for vals in group.values():model.Add(sum(vals)<=1)
 for (wid,day),vals in days.items():
  if wid not in block_config(work)['moving']:model.Add(sum(vals)<=1)
 for ids in sync.values():
  for other in ids[1:]:
   for i in d['slots']:model.Add(v.get((other,i['slot_id']),0)==v.get((ids[0],i['slot_id']),0))
 for k,rule in enumerate(E.FACILITY_RULES):
  if rule.get('max') is not None:
   for sl,vals in facility[k].items():model.Add(sum(vals)+E.FACILITY_FIXED[k].get(sl,0)<=rule['max'])
 # 초기 배치는 시간표 최적화가 아니다. 이미 유효한 위치는 그대로 보존한다.
 at={(i['day'],i['period']):i['slot_id'] for i in d['slots']};old={n:at.get(tuple(previous[o['id']])) for n,o in enumerate(occ) if o['id'] in previous}
 if old:
  model.Minimize(sum(var for (n,sl),var in v.items() if n in old and sl!=old[n]))
  for (n,sl),var in v.items():model.AddHint(var,int(old.get(n)==sl))
 sv=cp.CpSolver();sv.parameters.max_time_in_seconds=seconds;sv.parameters.num_search_workers=1;sv.parameters.cp_model_presolve=True
 done=threading.Event()
 def watch_cancel():
  while not done.wait(.05):
   if cancel_event is not None and cancel_event.is_set():sv.StopSearch();return
 monitor=threading.Thread(target=watch_cancel,daemon=True);monitor.start()
 try:status=sv.Solve(model)
 finally:done.set()
 if cancel_event is not None and cancel_event.is_set():raise ValueError('준비를 중단했습니다. 입력과 이전 배치는 유지했습니다.')
 if status not in (cp.FEASIBLE,cp.OPTIMAL):raise ValueError('이동수업 초기 배치: '+('교사·차수·잠금·반·교실·기존 일반수업 조건이 충돌합니다.' if status==cp.INFEASIBLE else '제한 시간 내 배치 미발견입니다. 탐색 설정을 확인하세요.')+' 기존 배치표는 유지했습니다.')
 for (n,sl),var in v.items():
  if sv.Value(var):
   for c in occ[n]['participants']:
    cell=ws.cell(rmap[occ[n]['grade'],c],d['slots'][sl]['col']+1)
    if cell.value not in (None,''):raise RuntimeError(f'{cell.coordinate}: 기존 수업을 덮어쓰는 이동 초기 배치를 차단했습니다.')
    cell.value=occ[n]['code']
 # 전체 해를 찾고 덮어쓰기 검사까지 통과한 경우에만 원본에 반영한다.
 for row in ws.iter_rows():
  for cell in row:table['Sheet1'].cell(cell.row,cell.column).value=cell.value
 write_json_sheet(table,'차수잠금ID',user_locks)

# 가상 교사는 비교 전용이다. 교사 명단·실제 교사 충돌·결과 시간표에는 넣지 않는다.
def virtual_specs(d,plan,cfg):
 E=backend();groups={};fixed={(f['grade'],f['cls'],f['slot']) for f in E.FIXED_SUBJECT_CELLS}
 for g,c in d['classes']:
  units=[u['id'] for u in plan['units'] if u['grade']==g and c in u['cells']]
  if not units:continue
  available=[i['slot_id'] for i in d['slots'] if i['period']<=read_json_sheet(d['wb'],'연간이동구조',{}).get('grade_periods',{}).get(str(g),d['settings']['periods'])[i['day']] and (not d['blocked'][g,c,i['slot_id']] or plan['kind'](g,c,i['slot_id'])[0]=='code' or (g,c,i['slot_id']) in fixed)]
  key=(g,tuple(units),tuple(available));groups.setdefault(key,[]).append(c)
 specs=[]
 for n,((g,units,available),homes) in enumerate(sorted(groups.items())):
  for sample in range(cfg['samples']):
   specs.append(dict(id=f'{n}_{sample}',grade=g,homes=homes,units=list(units),available=list(available),sample=sample,moving_hours=min(cfg['cap'],len(units)),normal_hours=min(cfg['cap'],max(0,len(available)-len(units)))))
 return specs

def inject_virtual_teachers(model,x,by_teacher,puzzle_slots,teacher_slots,slots,y,plan):
 if not plan or not plan.get('virtual_specs'):return
 plan['hard_boundary']=len(model.Proto().constraints)
 plan['virtual_names']=[];plan['virtual_rows']=[];cfg=plan['staged_cfg'];uid={u['id']:u for u in plan['units']}
 for spec in plan['virtual_specs']:
  row=dict(spec)
  for side in ('moving','normal'):
   name=VIRTUAL_PREFIX+spec['id']+'_'+side;pid=900000000+len(plan['virtual_names']);hours=spec[side+'_hours'];ordered=list(spec['available']);random.Random(cfg['seed']+int(spec['id'].split('_')[0])*101+spec['sample']*1009).shuffle(ordered)
   # 같은 난수 순서를 두 집단과 모든 후보에서 공통으로 사용한다.
   prefix=0;selected=[]
   for k,s in enumerate(ordered):
    occupied=sum(y.get((u,s),0) for u in spec['units']);active=occupied if side=='moving' else 1-occupied
    pick=model.NewBoolVar(f'virtual_{pid}_{s}');below=model.NewBoolVar(f'virtual_cap_{pid}_{s}')
    model.Add(prefix<=cfg['cap']-1).OnlyEnforceIf(below);model.Add(prefix>=cfg['cap']).OnlyEnforceIf(below.Not())
    model.Add(pick<=active);model.Add(pick<=below);model.Add(pick>=active+below-1)
    x[pid,s]=pick;teacher_slots[name,s].append(pid);selected.append(pick)
    count=model.NewIntVar(0,k+1,f'virtual_prefix_{pid}_{k}');model.Add(count==prefix+active);prefix=count
   model.Add(sum(selected)==hours);by_teacher[name]=[pid]*hours;puzzle_slots[pid]=list(spec['available']);plan['virtual_names'].append(name);row[side+'_name']=name;row[side+'_pid']=pid
  plan['virtual_rows'].append(row)

def capture_model(E,*args,**kwargs):
 old=getattr(E,'MODEL_BUILD_ONLY',False);old_move=getattr(E,'MOVE_MODEL_ONLY',False);E.MODEL_BUILD_ONLY=True;E.MOVE_MODEL_ONLY=True
 try:return E.build_and_solve_model(*args,**kwargs)
 finally:E.MODEL_BUILD_ONLY=old;E.MOVE_MODEL_ONLY=old_move

def normal_residual_jobs(d,puzzles,candidates,moving_plan=None):
 """확정 일반수업을 뺀 필요 시수와 가능 시간. 담당 미지정 과목 고정은 보수적으로 생략한다."""
 E=backend();fixed=list(E.FIXED_SUBJECT_CELLS)
 if any(not f.get('teacher') for f in fixed):return []
 groups=defaultdict(list);count=Counter();class_busy=defaultdict(set);teacher_busy=defaultdict(set);subject_days=defaultdict(set);info={s['slot_id']:s for s in d['slots']};bounds=read_json_sheet(d['wb'],'연간이동구조',{}).get('grade_periods',{})
 for f in fixed:
  key=f['grade'],f['cls'],f['subject'],f['teacher'];count[key]+=1;class_busy[key[:2]].add(f['slot']);teacher_busy[f['teacher']].add(f['slot']);subject_days[key[:3]].add(info[f['slot']]['day'])
 for p in puzzles:groups[p['grade'],p['class'],p['subject'],p['teacher']].append(p)
 result=[]
 for key,ps in sorted(groups.items()):
  g,c,subject,teacher=key;remaining=len(ps)-count[key]
  if remaining<=0:continue
  available=[];busy=moving_plan['busy'] if moving_plan else d['busy']
  for sl in sorted(set().union(*(set(candidates.get(p['id'],[])) for p in ps))):
   at=info[sl]
   if sl in class_busy[g,c] or sl in teacher_busy[teacher] or busy[teacher,sl] or E.childcare_blocked(teacher,sl) or (key[:3] not in normal_block_map(d['wb']) and at['day'] in subject_days[key[:3]]):continue
   if bounds and at['period']>bounds[str(g)][at['day']]:continue
   blocked=d['blocked'][g,c,sl]
   if blocked and not (moving_plan and moving_plan['kind'](g,c,sl)[0]=='code'):continue
   available.append(sl)
  result.append(dict(key=key,remaining=remaining,fixed=count[key],required=len(ps),available=available))
 return result

def normal_capacity_issues(d,puzzles,candidates):
 E=backend();jobs=normal_residual_jobs(d,puzzles,candidates);issues=[];by_teacher=defaultdict(list);info={s['slot_id']:s for s in d['slots']}
 for job in jobs:
  g,c,subject,teacher=job['key'];days={info[s]['day'] for s in job['available']};by_teacher[teacher].extend([job]*job['remaining'])
  if (len(job['available']) if (g,c,subject) in normal_block_map(d['wb']) else len(days))<job['remaining']:
   detail=f'{g}학년 {c}반 · {subject} · {teacher}: 필요 {job["required"]}시간, 기존 고정 {job["fixed"]}시간, 남은 {job["remaining"]}시간. 교사·반·교실·금지·같은 요일 중복을 함께 지키는 가능 시간은 {len(job["available"])}칸({len(days)}일)입니다.'
   issues.append(E.issue('치명적','일반수업 가능 시간 부족',detail,'table','Sheet1','', '수정 탭에서 관련 수업의 고정을 해제하거나 금지 조건·이동 차수 위치를 확인하세요. 교사 배정은 자동으로 바꾸지 않습니다.'))
 for teacher,items in sorted(by_teacher.items()):
  match={}
  def augment(index,seen):
   for sl in items[index]['available']:
    if sl in seen:continue
    seen.add(sl)
    if sl not in match or augment(match[sl],seen):match[sl]=index;return True
   return False
  maximum=sum(augment(i,set()) for i in range(len(items)))
  if maximum<len(items):
   lessons=' / '.join(f'{j["key"][0]}-{j["key"][1]} {j["key"][2]} {j["remaining"]}시간' for j in jobs if j['key'][3]==teacher)
   issues.append(E.issue('치명적','교사 잔여 시간 부족',f'{teacher}: 남은 {len(items)}시간을 넣어야 하지만 서로 겹치지 않게 넣을 수 있는 시간은 최대 {maximum}칸입니다. 대상: {lessons}','table','Sheet1','','관련 반의 일반수업 고정·금지 조건과 이동수업 위치를 확인하세요.'))
 return issues

def add_residual_capacity_constraints(model,y,d,plan,puzzles):
 # 부분 수정에서는 기존 고정 일반수업을 유지한 채 남은 과목의 날별·교사별 용량을 보존한다.
 if not backend().FIXED_SUBJECT_CELLS:return
 jobs=normal_residual_jobs(d,puzzles,plan['candidates'],plan);by_teacher=defaultdict(list);info={s['slot_id']:s for s in d['slots']}
 for n,job in enumerate(jobs):
  g,c,subject,teacher=job['key'];daily=defaultdict(list);free={}
  for sl in job['available']:
   blockers=[y[u['id'],sl] for u in plan['units'] if (u['id'],sl) in y and (teacher in u['teachers'] or (u['grade']==g and (c in u['cells'] or c in u['rooms'])))]
   busy=model.NewBoolVar(f'residual_busy_{n}_{sl}')
   if blockers:model.AddMaxEquality(busy,blockers)
   else:model.Add(busy==0)
   free[sl]=1-busy;daily[info[sl]['day']].append(1-busy)
  days=[]
  for day,values in daily.items():
   available=model.NewBoolVar(f'residual_day_{n}_{day}');model.AddMaxEquality(available,values);days.append(available)
  model.Add((sum(free.values()) if (g,c,subject) in normal_block_map(d['wb']) else sum(days))>=job['remaining']);by_teacher[teacher].append((job,free))
 for n,(teacher,items) in enumerate(sorted(by_teacher.items())):
  by_slot=defaultdict(list)
  for job,free in items:
   for sl,value in free.items():by_slot[sl].append(value)
  available=[]
  for sl,values in by_slot.items():
   can=model.NewBoolVar(f'residual_teacher_{n}_{sl}');model.AddMaxEquality(can,values);available.append(can)
  model.Add(sum(available)>=sum(job['remaining'] for job,free in items))

def solve_movement_candidate(d,plan,puzzles,cfg,previous=None,excluded=(),index=0):
 E=backend();plan=copy.deepcopy(plan);plan['staged_cfg']=cfg;plan['virtual_specs']=virtual_specs(d,plan,cfg);plan['keep']=False
 # 사용자 고정 일반수업의 교사 시간은 미리 예약한다.
 reserved=defaultdict(set)
 for fx in E.FIXED_SUBJECT_CELLS:
  if fx.get('teacher'):reserved[fx['teacher']].add(fx['slot'])
 for u in plan['units']:
  u['allowed']=[s for s in u['allowed'] if not any(s in reserved[t] for t in u['teachers'])]
 for pid,uid,t in plan['pseudo']:plan['pseudo_slots'][pid]=list(plan['units'][uid]['allowed'])
 if any(not u['allowed'] for u in plan['units']):return dict(status='INFEASIBLE',reason='이동 차수와 사용자 고정수업·금지 조건 충돌')
 saved=(E.TEACHER_FIXED_DETAILS,E.FACILITY_FIXED,E.FIXED_SUBJECT_CELLS)
 E.TEACHER_FIXED_DETAILS=plan['details'];E.FACILITY_FIXED=plan['facility_fixed'];E.FIXED_SUBJECT_CELLS=[]
 try:model,x,meta=capture_model(E,[],defaultdict(list),defaultdict(list),{},d['slots'],plan['busy'],move_plan=plan)
 finally:E.TEACHER_FIXED_DETAILS,E.FACILITY_FIXED,E.FIXED_SUBJECT_CELLS=saved
 soft_end=len(model.Proto().constraints)
 for placement in excluded:model.Add(sum(meta['move_y'].get((u,s),0) for u,s in placement.items())<=len(placement)-1)
 # 일반수업에 남겨야 하는 교사별 시간 용량: 필요조건이며 전체 배치의 충분조건은 아니다.
 jobs=defaultdict(list)
 for p in puzzles:jobs[p['teacher']].append(p)
 for t,ps in jobs.items():
  free=[]
  for sl in d['slots']:
   s=sl['slot_id']
   if plan['busy'][t,s] or E.childcare_blocked(t,s):continue
   if not any(s in plan['candidates'][p['id']] for p in ps):continue
   blockers=[meta['move_y'][u['id'],s] for u in plan['units'] if t in u['teachers'] and (u['id'],s) in meta['move_y']]
   free.append(1-sum(blockers))
  model.Add(sum(free)>=len(ps))
 # 같은 교실 사용 패턴을 가진 일반수업은 이동시간을 제외한 날별 용량도 확인한다.
 profiles=defaultdict(list)
 for p in puzzles:
  blocked=tuple(u['id'] for u in plan['units'] if u['grade']==p['grade'] and p['class'] in u['rooms'])
  profiles[p['teacher'],p['grade'],blocked].append(p)
 for (teacher,g,blocked),ps in profiles.items():
  if not blocked:continue
  daily=[];max_per_day=sum(2 if (g,c,subj) in normal_block_map(d['wb']) else 1 for c,subj in {(p['class'],p['subject']) for p in ps})
  for day in DAYS:
   available=[]
   for i in d['slots']:
    sl=i['slot_id']
    if i['day']!=day or E.childcare_blocked(teacher,sl) or plan['busy'][teacher,sl]:continue
    if not any(sl in plan['candidates'][p['id']] for p in ps):continue
    blockers={u['id'] for u in plan['units'] if teacher in u['teachers'] or u['id'] in blocked};vals=[meta['move_y'][u,sl] for u in blockers if (u,sl) in meta['move_y']]
    busy=model.NewBoolVar(f'normal_window_{teacher}_{g}_{day}_{sl}_{ps[0]["id"]}')
    if vals:model.AddMaxEquality(busy,vals)
    else:model.Add(busy==0)
    available.append(1-busy)
   cap=model.NewIntVar(0,max_per_day,f'daily_window_{teacher}_{g}_{day}_{ps[0]["id"]}');model.AddMinEquality(cap,[sum(available),max_per_day]);daily.append(cap)
  model.Add(sum(daily)>=len(ps))
 add_residual_capacity_constraints(model,meta['move_y'],d,plan,puzzles)
 add_block_residual_constraints(model,meta['move_y'],d,plan,puzzles)
 real=[v for t,v in meta['teacher_original_penalty_vars'].items() if not t.startswith(VIRTUAL_PREFIX) and any(t in u['teachers'] for u in plan['units'])];real_sum=sum(real);nreal=max(1,len(real));pairs=plan.get('virtual_rows',[]);npairs=max(1,len(pairs));gaps=[];virtual_total=[]
 for row in pairs:
  a=meta['teacher_original_penalty_vars'][row['moving_name']];b=meta['teacher_original_penalty_vars'][row['normal_name']];gap=model.NewIntVar(0,100000000,'virtual_gap_'+row['id']);model.AddAbsEquality(gap,a-b);gaps.append(gap);virtual_total.extend((a,b))
 if previous is not None:
  lower=math.floor(previous*nreal)+cfg['raise_points']*nreal;upper=lower+cfg['raise_points']*nreal*3
  model.Add(real_sum>=lower);model.Add(real_sum<=upper)
 model.Minimize(real_sum*npairs+sum(virtual_total)*nreal+cfg['gap_weight']*sum(gaps)*nreal)
 sv=cp.CpSolver();sv.parameters.max_time_in_seconds=cfg['move_seconds'];sv.parameters.num_search_workers=1;sv.parameters.cp_model_presolve=True;sv.parameters.random_seed=cfg['seed']+index*17;sv.parameters.randomize_search=True
 sv.parameters.linearization_level=0
 hard=model.Clone();hard.ClearObjective();constraints=[c for j,c in enumerate(model.Proto().constraints) if j<plan['hard_boundary'] or j>=soft_end];hard.Proto().constraints.clear();hard.Proto().constraints.extend(constraints);warm=cp.CpSolver();warm.parameters.copy_from(sv.parameters);warm.parameters.max_time_in_seconds=max(2,cfg['move_seconds']*0.55)
 started=time.monotonic();hard_status=E.solve_with_stop(warm,hard,E.stop_requested)
 if hard_status in (cp.FEASIBLE,cp.OPTIMAL):
  hinted=set()
  for var in meta['move_y'].values():
   if var.Index() not in hinted:model.AddHint(var,warm.Value(var));hinted.add(var.Index())
 sv.parameters.max_time_in_seconds=max(1,cfg['move_seconds']-(time.monotonic()-started))
 status=E.solve_with_stop(sv,model,E.stop_requested)
 if status not in (cp.FEASIBLE,cp.OPTIMAL) and hard_status in (cp.FEASIBLE,cp.OPTIMAL):
  # 1차 만족 해의 수업 위치를 고정하고 같은 벌점 목적함수로 정확히 채점한다.
  scoring=model.Clone();scoring.ClearHints()
  for (u,sl),var in meta['move_y'].items():scoring.Add(scoring.GetBoolVarFromProtoIndex(var.Index())==warm.Value(var))
  fallback=cp.CpSolver();fallback.parameters.copy_from(sv.parameters);fallback.parameters.max_time_in_seconds=3
  st=E.solve_with_stop(fallback,scoring,E.stop_requested)
  if st in (cp.FEASIBLE,cp.OPTIMAL):sv=fallback;status=cp.FEASIBLE
 result=dict(status=sv.StatusName(status),virtual=[],wall_seconds=time.monotonic()-started)
 if status not in (cp.FEASIBLE,cp.OPTIMAL):return result
 placement={u:s for (u,s),v in meta['move_y'].items() if sv.Value(v)};result.update(placement=placement,moving_mean=sv.Value(real_sum)/nreal,objective=sv.ObjectiveValue())
 for row in pairs:
  rec={k:row[k] for k in ('grade','homes','sample','moving_hours','normal_hours')}
  for side in ('moving','normal'):
   rec[side+'_score']=sv.Value(meta['teacher_original_penalty_vars'][row[side+'_name']]);rec[side+'_slots']=[s for s in row['available'] if sv.Value(x[row[side+'_pid'],s])]
  rec['gap']=abs(rec['moving_score']-rec['normal_score']);result['virtual'].append(rec)
 return result

# 고정반은 학교 지정 과목의 실제 행으로 옮긴다. 원래 선택 ID만 이력으로 보존한다.
def invalidate_structural_result(term,reason):
 if term.get('result') or term.get('result_bytes'):
  term['result_signature']='stale:'+stable_digest(dict(reason=reason,waves=term.get('waves',[])))
  term['result_stale_reason']=reason

def remove_imported_grade_homes(term,subjects,grades):
 records=[r for r in term.get('detached_fixed',[]) if r['grade'] in grades];ids={r['lesson_id'] for r in records}
 for name in backend().subject_sheet_names(subjects):
  ws=subjects[name];rows=list(ws.values)
  for row in range(len(rows),1,-1):
   values=rows[row-1]
   if len(values)>14 and values[14] in ids:
    term['extras'].pop(allocation_normal_key(name,row,ws),None);ws.delete_rows(row)
 term['detached_fixed']=[r for r in term.get('detached_fixed',[]) if r['grade'] not in grades]

def materialize_fixed_homes(term,table,subjects):
 proposed=copy.deepcopy(term);origins=proposed.setdefault('detached_fixed',[]);pending=[(w['id'],s['id'],s['fixed']) for w in proposed['waves'] for s in w['sections'] if s.get('fixed')]
 if not pending:return proposed
 for wid,sid,home in pending:
  section=next(s for w in proposed['waves'] if w['id']==wid for s in w['sections'] if s['id']==sid)
  if len(section.get('teachers',[]))>4:raise ValueError('학교 지정 과목의 담당 교사는 최대 4명입니다.')
 for wid,sid,home in pending:
  proposed=configure_fixed_home(proposed,wid,sid,home)
 if '고정반수업' in subjects:subjects.remove(subjects['고정반수업'])
 if '학교지정과목' not in subjects:
  ws=subjects.create_sheet('학교지정과목');ws.append(['학년','교과','과목','학점','반','이동수업']+[v for n in range(1,5) for v in (f'교사{n}',f'시수{n}')]+['수업ID'])
 ws=subjects['학교지정과목'];origins=proposed['detached_fixed']
 for wid,sid,home in pending:
  wave=next(w for w in proposed['waves'] if w['id']==wid);section=next(s for s in wave['sections'] if s['id']==sid);snapshot=copy.deepcopy(wave);lesson_id='fixed:'+sid
  if len(section.get('teachers',[]))>4:raise ValueError('학교 지정 과목의 담당 교사는 최대 4명입니다.')
  values=[wave['grade'],section['bucket'],section['subject'],wave['hours'],home,None]
  for n in range(4):part=section['teachers'][n] if n<len(section['teachers']) else {};values.extend([part.get('teacher'),part.get('hours')])
  values.append(lesson_id);ws.append(values);row=ws.max_row
  origins.append(dict(lesson_id=lesson_id,wave_id=wid,section_id=sid,home=home,grade=wave['grade'],subject=section['subject'],wave=snapshot,section=copy.deepcopy(section)))
  key=allocation_normal_key(ws.title,row,ws);proposed['extras'][key]=list(proposed['extras'].get(sid,[]));wave['sections']=[s for s in wave['sections'] if s['id']!=sid];wave['participants']=[c for c in wave['participants'] if c!=home]
  for sec in wave['sections']:sec['allowed']=[c for c in sec.get('allowed',wave['participants']) if c!=home]
 proposed['waves']=[w for w in proposed['waves'] if w['sections'] and w['participants']];proposed['moves_dirty']=True;proposed['assignment_needs_seed']=True;proposed['fixed_home_schema']=2;backend().style_sheet(ws);ws.column_dimensions['O'].hidden=True
 invalidate_structural_result(proposed,'고정반을 학교 지정 과목으로 옮겨 시간 연결이 변경되었습니다. 다시 편성한 뒤 학생 시간표를 출력하세요.')
 return proposed

_previous_validate_staged=validate_moves
def validate_moves(term,require_teachers=True):
 if not term.get('detached_fixed'):return _previous_validate_staged(term,require_teachers)
 view=copy.deepcopy(term);detached={r['section_id']:r for r in view['detached_fixed']}
 for st in view.get('students',[]):
  for wid,sid in list(st.get('assignments',{}).items()):
   if sid in detached:
    rec=detached[sid]
    if (wid,int(st['grade']),int(st['home']))!=(rec['wave_id'],rec['grade'],rec['home']):raise ValueError(st['name']+': 학교 지정 과목으로 옮긴 고정반 연결이 맞지 않습니다.')
    del st['assignments'][wid]
 for rec in view['detached_fixed']:view['courses'].append(dict(name=rec['subject'],grade=rec['grade'],elective=False))
 return _previous_validate_staged(view,require_teachers)

def restore_detached_home(term,table,subjects,lesson_id):
 proposed=copy.deepcopy(term);rec=next((r for r in proposed.get('detached_fixed',[]) if r['lesson_id']==lesson_id),None)
 if not rec:raise ValueError('이동수업에서 분리한 학교 지정 과목을 선택하세요.')
 where=next(((subjects[name],r) for name in backend().subject_sheet_names(subjects) for r,values in enumerate(list(subjects[name].values)[1:],2) if len(values)>14 and values[14]==lesson_id),None)
 if not where:raise ValueError('원래 수업 행을 찾을 수 없습니다.')
 ws,row=where
 original=(rec['grade'],rec['home'],rec['wave']['hours'])
 current=(integer(ws.cell(row,1).value,'학년',1,3),integer(ws.cell(row,5).value,'본반',1,60),integer(ws.cell(row,4).value,'학점',1,12))
 if current!=original:raise ValueError(f'이동 차수로 복원하려면 원래 {original[0]}학년 {original[1]}반 · {original[2]}학점과 같아야 합니다. 학교 지정 과목에서 학년·반·학점을 확인하세요.')
 parts=[dict(teacher=ws.cell(row,7+2*n).value,hours=ws.cell(row,8+2*n).value) for n in range(4) if ws.cell(row,7+2*n).value or ws.cell(row,8+2*n).value not in (None,'')]
 for part in parts:
  if not str(part['teacher'] or '').strip():raise ValueError('담당 시수에 해당하는 교사를 먼저 입력하세요.')
  assert_registered(part['teacher'],proposed['roster']);part['hours']=integer(part['hours'],'담당 시수',1,original[2])
 if parts and sum(part['hours'] for part in parts)!=original[2]:raise ValueError('원래 차수의 학점과 담당 교사 시수 합계가 다릅니다.')
 ws,row=where;sec=copy.deepcopy(rec['section']);sec.update(subject=ws.cell(row,3).value,bucket=ws.cell(row,2).value,fixed=None,room=rec['wave'].get('fixed_original_rooms',{}).get(rec['section_id'],rec['section']['room']),teachers=parts);wave=next((w for w in proposed['waves'] if w['id']==rec['wave_id']),None)
 proposed['extras'][rec['section_id']]=list(proposed['extras'].get(allocation_normal_key(ws.title,row,ws),proposed['extras'].get(rec['section_id'],[])))
 if wave is None:wave={k:copy.deepcopy(v) for k,v in rec['wave'].items() if k!='sections'};wave['sections']=[];wave['participants']=[];proposed['waves'].append(wave)
 occupant=next((other for other in wave['sections'] if other['room']==sec['room']),None)
 if occupant:
  oldroom=rec['section']['room'];occupant['room']=oldroom if oldroom not in {other['room'] for other in wave['sections'] if other is not occupant} else next(n for n in range(1,61) if n not in {other['room'] for other in wave['sections']})
 wave['sections'].append(sec);wave['participants']=sorted(set(wave['participants'])|{rec['home']});proposed['detached_fixed']=[r for r in proposed['detached_fixed'] if r['lesson_id']!=lesson_id];removed={r['home'] for r in proposed['detached_fixed'] if r['wave_id']==wave['id']}
 for s in wave['sections']:s['allowed']=[c for c in rec['wave'].get('fixed_original_allowed',{}).get(s['id'],s.get('allowed',wave['participants'])) if c not in removed]
 validate_moves(proposed,require_teachers=False);ws.delete_rows(row);proposed['moves_dirty']=True;proposed['assignment_needs_seed']=True;invalidate_structural_result(proposed,'학교 지정 과목을 이동 차수로 복원했습니다. 다시 편성한 뒤 학생 시간표를 출력하세요.');return proposed

AI_REVIEW_PROMPT='''첨부한 만두 시간표 세이브 파일의 ai_review를 먼저 읽고 시간표 편성에 관한 조언을 해 주세요. 프로그램 코드 없이 자료에 근거해 검토하고, 원본은 수정하지 마세요.
교사·과목·분담 시수는 솔버 실행 전에 확정됩니다. 연결된 이동 차수는 교사·분반·학생 구성을 유지한 채 전체가 움직입니다. 고정반은 이동 차수에서 빠져 학교 지정 일반수업이 되며 시간 잠금과 다릅니다.
반별학점계획과 class_credit_input_audit의 기준·입력 학점을 확인하세요. 이동 차수에 분반이나 교사가 여러 명이어도 본반 학생의 학점은 해당 주간 회차 수만 한 번 셉니다. 선택을 고정반으로 분리한 학점도 선택 학점에 포함합니다. 기준 자료가 없으면 학점 충족을 확정하지 말고, 학생 자료가 없으면 학생별 선택과목 학점 검증은 불가하다고 밝히세요.
학생 자료가 있으면 student_input_audit의 개인 선택·분반 연결·예정 시수를 확인하세요. 완성 결과의 학생별시간표검증·학생검증상세·학생과목별시수가 있으면 실제 교시 중복·수업 누락·선택 학점·담당 교사·교실도 검토하세요. 입력 일치와 실제 결과 검증을 구분하고, 원본·기준이 없으면 검증 통과라고 단정하지 마세요.
먼저 2·3학년 이동수업을 함께 배치하고 그 위치를 고정한 뒤 1학년 및 나머지 일반수업을 편성합니다. 다음 이동 배치는 완성 시간표의 개선 목적이며 실패 자동 복구가 아닙니다. 가상 교사는 실제 교사가 아니며 이동/일반 시간대의 무작위 최대18시수 표본을 동일 벌점표로 비교합니다.
확인할 항목: 명단에 없는 교사, 허용 교과, 일반+이동 총 시수, 계산기 분배, 같은 동시 차수·회차 안의 교사 중복, 연결 차수의 구성, 교사·반·교실 동시간 중복, 교사 후보 시간 부족, 학년별 교시·육아시간·잠금·금지, 고정반 중복 합산·학생 연결, 다과목·다학년 집중, 1·7·4·5교시 기회 보정, 실제 기록이 있을 때만 학기 비교 및 학생 개인 시간표.
같은 차수 안의 교사 중복은 차수 이동으로 해결되지 않습니다. 서로 다른 차수의 충돌과 구분하세요. 목표 시수와 실제 사용 가능 시간의 하드 상한도 구분하세요. 후보 시간을 계산하지 않고 불가능하다고 단정하지 마세요.
결과는 [확인된 문제 / 편성을 어렵게 할 수 있는 배정(추정) / 개선 조언 / 판단 불가]로 나누고, 학기·학년·교사·과목·차수·분반·입력 위치·수치 근거를 포함하세요. 특정 교사의 과목 변경을 제안하면 담당 가능 교과·총 시수·동시 담당을 확인하고 편성 시작 전 수정안으로만 제시하세요.
ai_review의 result_state가 stale이면 구조 변경 전 결과이므로 현재 시간표로 판단하지 마세요. unverified이면 현 입력과 결과 일치 여부가 확인되지 않은 상태입니다. 학생 자료·완성 시간표가 없으면 관련 검증을 했다고 말하지 마세요. UNKNOWN은 시간 내 미발견이며 INFEASIBLE과 다릅니다. 자료만으로 모르는 것은 모른다고 답하세요. 교사 배정의 적절성에 관한 조언은 가능하지만 모든 오류 발견이나 편성 가능성 증명을 보장하지 마세요.
원본 .manduy는 UTF-8 JSON입니다. terms[학기].table/subjects 및 result_bytes는 Base85의 XLSX입니다. 해독 도구가 없으면 ai_review의 읽을 수 있는 자료만 분석하고 빠진 범위를 밝히세요. ai_review는 저장 시점의 요약이며 원본 자료와 불일치하면 원본을 우선하고 불일치를 보고하세요.'''

def ai_review_payload(annual):
 data=copy.deepcopy(annual);review=dict(schema=1,generated_at=time.strftime('%Y-%m-%dT%H:%M:%S'),school=data.get('school'),year=data.get('year'),prompt=AI_REVIEW_PROMPT,terms={})
 for sem,term in data['terms'].items():
  table,subjects=decode_books(term);current_signature=work_signature(term,table,subjects);normal=[]
  for name in backend().subject_sheet_names(subjects):
   for r,row in enumerate(subjects[name].iter_rows(min_row=2,values_only=True),2):
    vals=list(row[:14])+[None]*max(0,14-len(row))
    if vals[2] and not vals[5]:normal.append(dict(sheet=name,row=r,grade=vals[0],bucket=vals[1],subject=vals[2],hours=vals[3],home=vals[4],teachers=[dict(teacher=vals[6+n*2],hours=vals[7+n*2]) for n in range(4) if vals[6+n*2]]))
  conditions={ws.title:[list(r) for r in ws.values] for ws in table if ws.title not in ('Sheet1',) and ws.title not in ('연간참고','연간이동구조')};result=term.get('result');review['terms'][sem]=dict(grade_periods=term['grade_periods'],class_counts=term['settings']['class_counts'],normal_lessons=normal,teacher_loads=teacher_allocation_summary(term,subjects,table),moving_occurrences=read_json_sheet(table,'연간이동구조',{}).get('occurrences',[]),fixed_table=[list(row) for row in table['Sheet1'].values],conditions=conditions,staged_settings=staged_config(table),student_count=len(term.get('students',[])),result_available=bool(term.get('result_bytes') or result and Path(result).is_file()),limits=['학생 자료가 없으면 선택·개인 시간표 검증 불가','완성 결과가 없으면 최종 시간 중복·벌점 검증 불가'])
  signature=str(term.get('result_signature') or '');review['terms'][sem]['result_state']='stale' if signature.startswith('stale:') else 'current' if signature and signature==current_signature else 'unverified';review['terms'][sem]['result_stale_reason']=term.get('result_stale_reason','');review['terms'][sem]['class_credit_input_audit']=class_credit_audit(table,subjects);student_audit=student_timetable_audit(term,None,table,subjects);review['terms'][sem]['student_input_audit']={k:student_audit[k] for k in ('available','rows','details','issues','note')};review['terms'][sem]['choice_structure_audit']=choice_structure_audit(term,annual.get('sisu_source',{}),require_rules=False)
 data['ai_review']=review;return data

_base_save_annual_staged=save_annual
def save_annual(path,annual):return _base_save_annual_staged(path,ai_review_payload(annual))

def staged_engine_main(args):
 E=backend();out=Path(args.output or Path(args.table).parent);out.mkdir(parents=True,exist_ok=True);E.WORK_DIR=str(out);E.TABLE_FILE=args.table;E.T2_FILE=args.t2;E.STOP_FILE=args.stop_file;E.FAIRNESS_ANCHOR=None;E.INITIAL_ASSIGNMENT={}
 if getattr(args,'parent_pid',None):E.watch_parent(args.parent_pid);E.lower_engine_priority()
 E.SOLVER_RUN_MODE=args.run_mode;E.SOLVER_SHORT_TIME=args.short_time;E.SOLVER_SHORT_RUNS=args.short_runs;E.SOLVER_MAX_TIME=args.long_time;E.BATCH_RUN_COUNT=1;E.BATCH_RUN_INDEX=1;E.ASK_RELIEF_FILE=None;E.SEARCH_WORKERS=1
 d=E.load_inputs(args.table,args.t2,E);issues=E.fast_check(d);issues.extend(compiled_wave_subject_issues(d['wb']));credit_audit=class_credit_audit(d['wb'],load_workbook(args.t2));issues.extend(credit_audit['issues'])
 for i in issues:print(f'[{i["level"]}] {i["category"]}: {i["detail"]}',flush=True)
 if any(i['level']=='치명적' for i in issues):print('[입력오류] 입력·교사 배정·편성 설정을 확인하세요.',flush=True);return 2
 signature=lesson_signature(load_workbook(args.t2),d['wb'])
 puzzles,bc,bt,candidates=E.build_input_puzzles(d);plan=E.build_move_plan(d,[1,2,3],puzzles,candidates);cfg=staged_config(d['wb'])
 if plan['fatal']:print('[입력오류] 이동 차수의 교사·잠금·가능 시간을 확인하세요.',flush=True);return 2
 if args.check_only:print('[사전점검] 입력 검사 통과. 교사 배정은 편성 중 변경하지 않습니다.',flush=True);return 0
 attempts=[];placements=[];best=None;previous=None;rounds=cfg['rounds'] if plan['units'] else 1
 for index in range(rounds):
  if E.stop_requested():break
  if index and best is None:break
  E.emit_progress(100*index/rounds,'이동수업 배치 · 가상 교사 비교' if not index else '완성 시간표 개선용 이동 배치')
  print(f'[단계편성] {index+1}/{rounds}: '+('이동수업 먼저 배치' if not index else '완성 결과 개선용 이동 배치 비교'),flush=True)
  if plan['units']:
   candidate=solve_movement_candidate(d,plan,puzzles,cfg,previous,placements,index);record={k:v for k,v in candidate.items() if k!='placement'};record['round']=index+1;attempts.append(record)
   if candidate['status'] not in ('FEASIBLE','OPTIMAL'):
    print('[정보] '+('더 높은 이동 평균 벌점 구간의 개선 후보 미발견. 기존 완성 결과를 유지합니다.' if best else '이동 배치 미발견. 교사 배정·하드 제약·탐색 설정을 확인하세요.')+' '+candidate['status'],flush=True);break
   placement=candidate['placement'];placements.append(placement);previous=candidate['moving_mean'];table=E.copy_book(d['wb']);E.apply_move_placement(table,d,plan,placement);print(f'[정보] 이동수업 평균 벌점 {previous:.2f} · 가상 교사 {len(candidate["virtual"])*2}명 · 각 최대 18시수. 이후 이동 차수 위치는 고정합니다.',flush=True)
  else:candidate=dict(virtual=[],moving_mean=0);table=E.copy_book(d['wb']);attempts.append(dict(round=1,status='NO_MOVING',virtual=[]))
  if lesson_signature(load_workbook(args.t2),table)!=signature:raise RuntimeError('교사·수업·이동 묶음 구성이 편성 중 변경되었습니다.')
  active=E.load_inputs(table,args.t2,E);pp,cc,tt,slots=E.build_input_puzzles(active);bounds=read_json_sheet(table,'연간이동구조',{}).get('grade_periods',{})
  room_busy={(u['grade'],room,placement[u['id']]) for u in plan['units'] for room in u['rooms']} if plan['units'] else set()
  for p in pp:
   slots[p['id']]=[s for s in slots[p['id']] if (p['grade'],p['class'],s) not in room_busy and not E.childcare_blocked(p['teacher'],s) and not active['busy'][p['teacher'],s] and (not bounds or active['slots'][s]['period']<=bounds[str(p['grade'])][active['slots'][s]['day']])]
  capacity_issues=normal_capacity_issues(active,pp,slots)
  if capacity_issues:
   attempts[-1]['normal_status']='INFEASIBLE';attempts[-1]['capacity_issues']=capacity_issues
   for problem in capacity_issues:print(f'[편성점검] {problem["category"]}: {problem["detail"]} {problem["fix"]}',flush=True)
   write_json(out/'편성실패_상세.json',dict(status='INFEASIBLE',issues=capacity_issues));break
  E.INITIAL_ASSIGNMENT={};E.PROGRESS_SPAN=(100*index/rounds,100*(index+1)/rounds)
  status,sv,x,meta=E.build_and_solve_model(pp,cc,tt,slots,active['slots'],active['busy'])
  attempts[-1]['normal_status']=sv.StatusName(status)
  if status not in (cp.FEASIBLE,cp.OPTIMAL):
   print('[편성점검] '+sv.StatusName(status)+': '+('현재 이동 배치에서 나머지 수업을 편성하지 못했습니다. 입력 자료·솔버 설정을 확인하세요. 실패 복구용으로 이동 차수를 재배정하지 않습니다.' if not best else '개선 후보의 나머지 수업 미편성. 앞서 완성한 결과를 보존합니다.'),flush=True);break
  objective=sv.ObjectiveValue()/meta.get('objective_scale',1);attempts[-1]['full_objective']=objective
  if best is None or objective<best['objective']:
   best=dict(objective=objective,data=active,status=status,solver=sv,x=x,puzzles=pp,meta=meta,candidate=candidate,round=index+1,edge=copy.deepcopy(E.EDGE_EXPECTED));print(f'[정보] 전체 시간표 개선 결과 보존: {objective:.2f}점',flush=True)
  else:print(f'[정보] 전체 벌점 {objective:.2f}점: 앞선 더 좋은 시간표를 유지합니다.',flush=True)
  # 다음 시도는 이 지점(완성 결과 확보)에서만 시작한다. 일반수업 위치는 입력 원본에서 새로 만든다.
 write_json(out/'단계편성_기록.json',dict(settings=cfg,attempts=attempts,best_round=best['round'] if best else None))
 E.PROGRESS_SPAN=(0,100)
 if best is None:
  if E.stop_requested():print('[중단결과] 완성된 전체 시간표가 없어 결과 엑셀을 저장하지 않았습니다. 입력과 이전 결과는 유지합니다.',flush=True)
  else:print('[편성실패] 전체 해 미발견. 입력 자료·솔버 설정을 확인하세요. UNKNOWN은 불가능 확정이 아닙니다.',flush=True)
  return 3
 active=best['data'];E.load_inputs(active['wb'],args.t2,E)
 if lesson_signature(load_workbook(args.t2),active['wb'])!=signature:raise RuntimeError('결과 저장 전 교사·수업 구성 변경을 감지했습니다.')
 report=dict(summary=[],input_issues=issues,feasible=True);path=E.write_result(active,best['status'],best['solver'],best['x'],best['puzzles'],report,best['meta'])
 if not path:return 4
 wb=load_workbook(path);ws=wb.create_sheet('교시_균형기준');ws.append(['교사','주당 시수','가능 시간 수','1교시 기준','7교시 기준','4교시 기준','5교시 기준'])
 for name,record in best['edge'].items():ws.append([name,record['hours'],record['available']]+[round(record['expected'][str(p)],3) for p in (1,7,4,5)])
 ws=wb.create_sheet('이동일반_가상비교');ws.append(['채택 회차','학년','본반','표본','이동 시수','일반 시수','이동 벌점','일반 벌점','차이','이동 칸','일반 칸'])
 for rec in best['candidate']['virtual']:ws.append([best['round'],rec['grade'],','.join(map(str,rec['homes'])),rec['sample']+1,rec['moving_hours'],rec['normal_hours'],rec['moving_score'],rec['normal_score'],rec['gap'],','.join(map(str,rec['moving_slots'])),','.join(map(str,rec['normal_slots']))])
 ws=wb.create_sheet('단계편성기록');ws.append(['회차','이동 상태','이동 평균 벌점','일반 상태','전체 벌점','채택'])
 for r in attempts:ws.append([r['round'],r['status'],r.get('moving_mean'),r.get('normal_status'),r.get('full_objective'),r['round']==best['round']])
 for name in ('교시_균형기준','이동일반_가상비교','단계편성기록'):E.style_sheet(wb[name])
 write_movement_views(wb,active['wb'])
 credit_errors=write_class_credit_audit(wb,active['wb'],load_workbook(args.t2));student_plan=read_json_sheet(active['wb'],'학생개별검증계획',{});student_audit=write_student_timetable_audit(wb,student_plan,active['wb'],load_workbook(args.t2)) if student_plan else dict(issues=[],available=False);wb.save(path);wb.close()
 if student_audit['available']:print('[학생검증] '+str(len(student_audit['rows']))+'명 · 오류 '+str(len(student_audit['issues']))+'건',flush=True)
 if student_audit['issues']:
  for issue in student_audit['issues'][:20]:print('[편성실패] '+issue['detail'],flush=True)
  return 6
 if credit_errors:
  for issue in credit_errors:print('[편성실패] '+issue['detail'],flush=True)
  return 5
 print('[결과파일] '+str(path),flush=True)
 if E.stop_requested():print('[중단결과] 확보한 최선의 완성 시간표를 검증하고 저장했습니다.',flush=True)
 E.emit_progress(100,'중단 · 최선 결과 저장 완료' if E.stop_requested() else '이동수업 고정 · 전체 시간표 편성 완료',best['objective']);return 0

_base_backend_staged_final=backend
def backend():
 E=_base_backend_staged_final();E.engine_main=staged_engine_main;return E

_PreviousFixedHomeWindow=FixedHomeWindow
class FixedHomeWindow(_PreviousFixedHomeWindow):
 def build_solver_pages(self):
  super().build_solver_pages();bar=QHBoxLayout();bar.addWidget(QLabel('완성 결과 개선용 이동 배치'));self.staged_rounds=QSpinBox();self.staged_rounds.setRange(1,8);self.staged_rounds.setValue(3);self.staged_rounds.setSuffix('안');bar.addWidget(self.staged_rounds);bar.addWidget(QLabel('이동 배치 탐색'));self.staged_seconds=QSpinBox();self.staged_seconds.setRange(1,300);self.staged_seconds.setValue(45);self.staged_seconds.setSuffix('초');bar.addWidget(self.staged_seconds);bar.addWidget(btn('AI 검토 안내 저장',lambda:self.guarded(self.export_ai_guide)));bar.addStretch();self.pages[4].insertLayout(1,bar);note=QLabel('교사·수업 구성은 유지합니다. 이동 차수를 먼저 배치·고정 → 일반수업 편성 → 완성 결과의 개선안 비교. 가상 교사는 각 최대 18시수로 이동/일반 시간대를 비교하며 실제 명단에는 추가되지 않습니다.');note.setWordWrap(True);self.pages[4].insertWidget(2,note)
 def build_moving(self):
  super().build_moving()
  if hasattr(self,'fixed_home_grid'):
   index=self.move_tabs.indexOf(self.fixed_home_grid.parentWidget())
   if index<0:index=next((i for i in range(self.move_tabs.count()) if self.move_tabs.tabText(i)=='고정반 · 독립 배치'),-1)
   if index>=0:self.move_tabs.removeTab(index)
 def build_normal(self):
  super().build_normal();self.pages[2].addWidget(btn('선택한 분리 수업을 이동 차수로 복원',lambda:self.guarded(self.restore_selected_fixed)))
 def stash(self):
  if not self.loading and hasattr(self,'staged_rounds') and hasattr(self,'legacy'):
   cfg=staged_config(self.legacy.table);cfg.update(rounds=self.staged_rounds.value(),move_seconds=self.staged_seconds.value());write_json_sheet(self.legacy.table,'단계편성설정',cfg)
  return super().stash()
 def restore_active(self):
  a,b=decode_books(self.term);proposed=materialize_fixed_homes(self.term,a,b);encode_books(proposed,a,b);self.annual['terms'][str(self.semester)]=proposed;super().restore_active();cfg=staged_config(self.legacy.table)
  if hasattr(self,'staged_rounds'):self.staged_rounds.setValue(cfg['rounds']);self.staged_seconds.setValue(cfg['move_seconds'])
  # 이전 UI가 빈 셀까지 포함해 서명한 파일은 같은 입력임을 확인한 뒤 변환한다.
  if self.term.get('result_signature')==legacy_work_signature(self.term,self.legacy.table,self.legacy.subjects):self.term['result_signature']=work_signature(self.term,self.legacy.table,self.legacy.subjects)
 def assign_teachers(self,*args,**kwargs):
  capture_move_locks(self.legacy.table);return super().assign_teachers(*args,**kwargs)
 def prepare_locked(self):
  self.stash();E=backend();oldterm=copy.deepcopy(self.term);oldtable,oldsubjects,oldsettings=self.legacy.table,self.legacy.subjects,self.legacy.settings
  try:
   a,b=E.copy_book(oldtable),E.copy_book(oldsubjects);proposed=materialize_fixed_homes(self.term,a,b);self.annual['terms'][str(self.semester)]=proposed;self.legacy.table,self.legacy.subjects=a,b;self.legacy.settings=copy.deepcopy(oldsettings)
   self.fill_normal();self.validate_allocations();self.apply_grade_limits();capture_move_locks(a)
   context=movement_seed_context(self.term,a,b);dirty=self.term.get('moves_dirty') or self.term.get('assignment_needs_seed') or self.term.get('seed_context')!=context
   if dirty and not self.term.get('native_moves_preserved'):
    compile_moves(self.term,a,b);seed_movements(self.term,a,b,max(20,self.staged_seconds.value()));self.term['moves_dirty']=False;self.term.pop('assignment_needs_seed',None)
   write_json_sheet(a,'반별학점계획',make_class_credit_plan(self.term,self.annual.get('sisu_source',{})));write_json_sheet(a,'학생개별검증계획',{k:copy.deepcopy(self.term.get(k,{} if k in ('settings','grade_periods','extras') else [])) for k in ('settings','grade_periods','roster','courses','waves','students','detached_fixed','extras')});student_input=student_timetable_audit(self.term,None,a,b);credit_audit=class_credit_audit(a,b)
   if student_input['issues']:raise ValueError('학생 개인 배정 검증 오류\n'+'\n'.join(i['detail'] for i in student_input['issues'][:16]))
   if credit_audit['issues']:raise ValueError('반별 학점 검증 오류\n'+'\n'.join(i['detail'] for i in credit_audit['issues'][:16]))
   self.term['seed_context']=movement_seed_context(self.term,a,b)
  except Exception:
   self.annual['terms'][str(self.semester)]=oldterm;self.legacy.table,self.legacy.subjects,self.legacy.settings=oldtable,oldsubjects,oldsettings;self.fill_normal();self.fill_moves();raise
  self.legacy.settings=backend().read_settings(self.legacy.table)[0];write_json_sheet(self.legacy.table,'연간참고',history_context(self.annual,self.semester));self.stash();self.legacy.rebuild();self.legacy.edited();self.mark()
 def set_fixed_home(self,wave_id,section_id,home):
  if not home:raise ValueError('학교 지정 과목 탭에서 분리 수업을 선택하여 이동 차수로 복원하세요.')
  self.stash();proposed=configure_fixed_home(self.term,wave_id,section_id,home);proposed=materialize_fixed_homes(proposed,self.legacy.table,self.legacy.subjects);encode_books(proposed,self.legacy.table,self.legacy.subjects);self.annual['terms'][str(self.semester)]=proposed;self.restore_active();self.mark();self.nav.setCurrentRow(2);self.status.setText('고정반을 이동 차수에서 제거하고 학교 지정 과목으로 옮겼습니다. 일반수업과 함께 편성합니다.')
 def restore_selected_fixed(self):
  r=self.normal_grid.currentRow()
  if r<0:raise ValueError('복원할 학교 지정 과목 행을 선택하세요.')
  name,row=self.normal_refs[r];ident=self.legacy.subjects[name].cell(row,15).value;self.stash();proposed=restore_detached_home(self.term,self.legacy.table,self.legacy.subjects,ident);encode_books(proposed,self.legacy.table,self.legacy.subjects);self.annual['terms'][str(self.semester)]=proposed;self.restore_active();self.mark();self.nav.setCurrentRow(3)
 def import_move_path(self,path):
  self.ensure_idle() if hasattr(self,'ensure_idle') else None
  self.stash();waves,students=read_moveplan(path,self.semester,self.term);grades={w['grade'] for w in waves};proposed=copy.deepcopy(self.term)
  if not grades:raise ValueError('가져올 이동 차수가 없습니다.')
  a=backend().copy_book(self.legacy.table);b=backend().copy_book(self.legacy.subjects)
  remove_imported_grade_homes(proposed,b,grades)
  proposed['waves']=[w for w in proposed['waves'] if w['grade'] not in grades]+waves;proposed['students']=[s for s in proposed['students'] if int(s['grade']) not in grades]+students;proposed['source']=Path(path).name
  validate_choice_reference(proposed);proposed=materialize_fixed_homes(proposed,a,b);validate_moves(proposed,require_teachers=False);proposed['moves_dirty']=True;proposed['assignment_needs_seed']=True;invalidate_structural_result(proposed,'이동수업 편성표를 교체했습니다. 다시 편성한 뒤 학생 시간표를 출력하세요.');encode_books(proposed,a,b)
  self.annual['terms'][str(self.semester)]=proposed;self.restore_active();self.mark()
  if len(grades)==1:self.move_grade_filter.setCurrentIndex(self.move_grade_filter.findData(next(iter(grades))))
  self.status.setText('이동수업 표를 교체했습니다. 해당 학년의 이전 고정반 수업을 정리하고 새 표의 고정반을 학교 지정 과목으로 옮겼습니다.')
 def export_ai_guide(self):
  self.stash();p,_=QFileDialog.getSaveFileName(self,'AI 검토 안내 저장','시간표_AI검토안내.md','Markdown (*.md)')
  if p:Path(p).write_text('# 시간표 AI 검토 안내\n\n세이브 파일(.manduy)과 이 안내를 AI에 함께 제공하세요. 저장 파일의 ai_review에는 읽을 수 있는 수업 목록·합산 시수·이동 차수·고정/금지 조건이 포함됩니다.\n\n'+AI_REVIEW_PROMPT,encoding='utf-8');self.status.setText('AI 검토 안내를 저장했습니다. 연간 저장 파일과 함께 업로드하세요.')

 def _set_editing_locked(self,locked):
  for index in (0,1,2,3,5):self.stack.widget(index).setEnabled(not locked)
  self.term_box.setEnabled(not locked)
 def run_fresh(self):
  if self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning:raise ValueError('진행 중인 편성을 중단한 뒤 새 편성을 실행하세요.')
  self.stash();oldterm=copy.deepcopy(self.term);oldtable,oldsubjects,oldsettings=self.legacy.table,self.legacy.subjects,self.legacy.settings
  try:
   table=backend().copy_book(oldtable);released=clear_normal_positions(table,oldsubjects);self.legacy.table=table
   if released:invalidate_structural_result(self.term,f'전체 새 편성: 일반수업 {released}칸의 위치 고정을 해제했습니다. 이전 결과는 참고용입니다.')
   self.term['seed_context']='';self.term['placement_mode']='fresh';self.run()
   self.status.setText(f'전체 새 편성 · 일반수업 {released}칸 고정 해제 · 교사 배정·금지·이동 차수 잠금 유지')
  except Exception:
   self.annual['terms'][str(self.semester)]=oldterm;self.legacy.table,self.legacy.subjects,self.legacy.settings=oldtable,oldsubjects,oldsettings;self.legacy.rebuild();self.fill_normal();self.fill_moves();raise
 def run(self):
  super().run()
  self._set_editing_locked(bool(self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning))
 def process_done(self,code,status):
  try:
   result=super().process_done(code,status)
   if code==0 and self.term.get('result_signature') and not self.term['result_signature'].startswith('stale:'):
    self.term.pop('result_stale_reason',None);self.term['seed_context']=movement_seed_context(self.term,self.legacy.table,self.legacy.subjects)
   return result
  finally:self._set_editing_locked(False)
 def personal(self):
  if str(self.term.get('result_signature','')).startswith('stale:'):raise ValueError(self.term.get('result_stale_reason') or '수업 구성이 바뀌었습니다. 다시 편성한 뒤 학생 시간표를 출력하세요.')
  return super().personal()

# 교사 자동 배정에서도 같은 교실 시간대를 공유하는 일반수업 묶음의 용량을 지킨다.
def assignment_window_limits(term,subjects,table,jobs,variables,model):
 E=backend();blank=E.copy_book(table);known={(o['grade'],o['code']) for o in read_json_sheet(table,'연간이동구조',{}).get('occurrences',[])}
 for row in blank['Sheet1'].iter_rows(min_row=2):
  home=E.class_key(row[0].value)
  if home:
   for cell in row[1:]:
    if (home[0],str(cell.value or '')) in known:cell.value=None
 d=E.load_inputs(blank,subjects,E);profiles=defaultdict(list);capacity={}
 for index,job in enumerate(jobs):
  if job['kind'] not in ('normal','fixed'):continue
  g,c=job['grade'],job['home'];blocked=tuple(sorted((w['id'],w['hours']) for w in effective_moving_waves(term['waves']) if w['grade']==g and any(int(s['room'])==c for s in w['sections'])))
  available=tuple(i['slot_id'] for i in d['slots'] if i['period']<=term['grade_periods'][str(g)][i['day']] and not d['blocked'][g,c,i['slot_id']]);key=(g,blocked,available);profiles[key].append((index,job));cap=max(0,len(available)-sum(h for wid,h in blocked));capacity[key]=cap
 for key,items in profiles.items():
  if not key[1]:continue
  for teacher in term['roster']:
   name=teacher['name'];terms=[]
   for index,job in items:
    if job['keep']:terms.extend(p['hours'] for p in job['parts'] if p['teacher']==name)
    elif (index,name) in variables:terms.append(job['hours']*variables[index,name])
    else:terms.extend(variables[index,h,name] for h in range(job['hours']) if (index,h,name) in variables)
   if terms:model.Add(sum(terms)<=capacity[key])
 locks=read_json_sheet(table,'차수잠금ID',{});clock=defaultdict(list)
 for index,job in enumerate(jobs):
  if job['kind']!='moving':continue
  for hour in range(job['hours']):
   lock=locks.get(job['wave_id']+':'+str(hour))
   if not lock:continue
   key=lock['day'],int(lock['period']);sl=next((i['slot_id'] for i in d['slots'] if (i['day'],i['period'])==key),None)
   for teacher in term['roster']:
    name=teacher['name'];var=variables.get((index,hour,name))
    if job['keep']:
     sequence=[p['teacher'] for p in job['parts'] for _ in range(p['hours'])];var=int(sequence[hour]==name)
    if var is None:continue
    clock[name,key].append(var)
    if sl is None or E.childcare_blocked(name,sl) or d['busy'][name,sl]:model.Add(var==0)
 for (name,key),variables_here in clock.items():
  reserved=any(fx.get('teacher')==name and (d['slots'][fx['slot']]['day'],d['slots'][fx['slot']]['period'])==key for fx in E.FIXED_SUBJECT_CELLS)
  model.Add(sum(variables_here)+int(reserved)<=1)

_previous_open_staged=FixedHomeWindow.open
def _open_staged(self):
 if self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning:self.error(ValueError('편성을 중단한 뒤 다른 작업 파일을 여세요.'));return
 return _previous_open_staged(self)
FixedHomeWindow.open=_open_staged

# 학생 검증은 화면용 반 시간표가 아니라 고정배치 원본과 개인 분반 연결을 대조한다.
def student_timetable_audit(term, result=None, table=None, subjects=None):
    E = backend()
    if table is None or subjects is None:
        table, subjects = decode_books(term)
    students = [s for s in term.get('students', []) if int(s.get('grade', 0)) in (2, 3)]
    report = dict(available=bool(students), rows=[], details=[], courses=[], schedules={}, issues=[],
                  note='학생 자료 없음 · 개인 시간표 검증 미실시' if not students else '학생별 선택·분반·실제 수업 시각·교사·교실을 대조합니다. 졸업 이수 요건 판정은 아닙니다.')
    if not students:
        return report
    own_book = isinstance(result, (str, Path))
    book = load_workbook(result, data_only=True) if own_book else result
    actual = book is not None
    meta = read_json_sheet(table, '연간이동구조', {})
    occurrences = meta.get('occurrences', [])
    by_wave = defaultdict(list)
    codes = {(int(o['grade']), str(o['code'])): o for o in occurrences}
    for o in occurrences:
        by_wave[o['wave']].append(o)
    waves = {w['id']: w for w in term.get('waves', [])}
    detached = {r['section_id']: r for r in term.get('detached_fixed', [])}
    names = set()
    normal = defaultdict(Counter)
    normal_teachers = defaultdict(set)
    normal_teacher_hours = defaultdict(Counter)
    for name in E.subject_sheet_names(subjects):
        for r in list(subjects[name].values)[1:]:
            if len(r) < 6 or not r[2] or r[5]:
                continue
            g, home, subject, hours = int(r[0]), int(r[4]), str(r[2]), int(r[3])
            normal[g, home][subject] += hours
            names.add(subject)
            for col in range(6, min(len(r), 14), 2):
                if r[col]:
                    normal_teachers[g, home, subject].add(str(r[col]))
                    normal_teacher_hours[g, home][subject, str(r[col])] += int(r[col+1] or 0)
    homes, positions, teacher_cells = {}, defaultdict(set), {}
    if actual and '고정배치' in book:
        ws = book['고정배치']
        slots = {c.column: E.slot_key(c.value) for c in ws[1] if E.slot_key(c.value)}
        for row in ws.iter_rows(min_row=2):
            key = E.class_key(row[0].value)
            if not key:
                continue
            homes[key] = {slots[c.column]: str(c.value or '') for c in row[1:] if c.column in slots}
            for slot, text in homes[key].items():
                if (key[0], text) in codes:
                    positions[key[0], text].add(slot)
    if actual and '교사시간표' in book:
        ws = book['교사시간표']
        slots = {c.column: E.slot_key(c.value) for c in ws[1] if E.slot_key(c.value)}
        teacher_cells = {str(row[0].value): {slots[c.column]: str(c.value or '') for c in row[1:] if c.column in slots}
                         for row in ws.iter_rows(min_row=2) if row[0].value}
    registered = {t['name'] for t in term.get('roster', [])}
    seen_ids, seen_numbers, seen_promoted = set(), set(), set()
    try:
        for st in students:
            sid, name = str(st.get('id', '')), str(st.get('name', ''))
            g, home = int(st['grade']), int(st['home'])
            number, promoted = st.get('number'), str(st.get('promoted_id', ''))
            label = f'{g}-{home}'
            first = len(report['details'])
            unknown = False
            schedule = defaultdict(list)
            expected = Counter(normal[g, home])
            observed = Counter()
            observed_normal_teachers = Counter()
            elective_hours = Counter()
            chosen = list(st.get('selections', {}).get(str(term['settings']['semester']), []))
            def problem(kind, text, subject='', slot=None, location='4. 선택과목 수업표 → 학생·분반 자료'):
                report['details'].append([promoted, name, label, kind,
                                          f'{slot[0]}{slot[1]}교시' if slot else '', subject, text, location])
            if not sid or sid in seen_ids or (g, home, number) in seen_numbers:
                problem('학생 식별', '학생 ID 또는 진급 반·번호가 비었거나 중복됩니다.')
            if promoted in seen_promoted:problem('학생 식별','진급 학번이 중복됩니다.')
            seen_promoted.add(promoted)
            seen_ids.add(sid)
            seen_numbers.add((g, home, number))
            if not st.get('previous_id') or not re.fullmatch(r'\d{4,5}', promoted) or not name:
                problem('학생 식별', '이름과 진급 전·후 학번을 확인하세요.')
            if len(chosen) != len(set(chosen)):
                problem('선택 중복', '선택과목 명단에 같은 과목이 중복됩니다.')
            if actual and (g, home) not in homes:
                problem('본반 누락', '결과의 고정배치 원본에 본반이 없습니다.', location='7. 결과·내보내기 → 결과 파일')
            if actual:
                for slot, text in homes.get((g, home), {}).items():
                    if (g, text) in codes or not text or text == '수업없음':
                        continue
                    if text == '창체':
                        schedule[slot].append(dict(subject='창체', teacher='', room=label, kind='활동'))
                        continue
                    subject, teacher = E.parse_fixed_subject(text, names)
                    if not subject:
                        problem('알 수 없는 수업', '본반 수업을 과목과 교사로 해석하지 못했습니다: ' + text, slot=slot)
                        continue
                    teacher = str(teacher or '')
                    observed[subject] += 1
                    observed_normal_teachers[subject, teacher] += 1
                    schedule[slot].append(dict(subject=subject, teacher=teacher, room=label, kind='본반'))
                    if not teacher or teacher not in normal_teachers[g, home, subject]:
                        problem('담당 교사', '학교 지정 과목의 담당 교사와 결과가 다릅니다.', subject, slot, '3. 학교 지정 과목')
                    if teacher_cells:
                        actual_cell = re.sub(r'\s', '', teacher_cells.get(teacher, {}).get(slot, ''))
                        if re.sub(r'\s', '', f'{label} {subject}') not in actual_cell:
                            problem('교사 시간표', f'{teacher} 시간표에 해당 본반·과목이 없습니다.', subject, slot, '7. 결과·내보내기 → 교사')
                    else:
                        unknown = True
            assigned_waves = set()
            for wid, section_id in st.get('assignments', {}).items():
                if section_id in detached:
                    rec = detached[section_id]
                    if (wid, g, home) != (rec['wave_id'], rec['grade'], rec['home']):
                        problem('고정반 연결', '학교 지정 과목으로 분리한 본반 연결이 다릅니다.', rec['subject'])
                    elective_hours[rec['subject']] += int(rec['wave']['hours'])
                    continue
                wave = waves.get(wid)
                sec = next((s for s in wave['sections'] if s['id'] == section_id), None) if wave else None
                if not wave or sec is None:
                    problem('분반 연결', '존재하지 않는 차수 또는 분반에 연결되어 있습니다.')
                    continue
                assigned_waves.add(wid)
                subject, hours = sec['subject'], int(wave['hours'])
                expected[subject] += hours
                elective_hours[subject] += hours
                if wave['grade'] != g or home not in wave['participants'] or home not in sec.get('allowed', wave['participants']):
                    problem('허용 반', '이 학생의 학년·본반이 분반의 허용 범위와 다릅니다.', subject)
                if subject not in chosen:
                    problem('선택 불일치', '신청하지 않은 과목에 배정되어 있습니다.', subject)
                if not actual:
                    continue
                sequence = [p['teacher'] for p in sec.get('teachers', []) for _ in range(int(p['hours']))]
                occs = by_wave.get(wid, [])
                if len(occs) != hours:
                    problem('차수 회차', f'예정 {hours}학점과 차수 원본 {len(occs)}회가 다릅니다.', subject)
                for o in occs:
                    found = positions[g, str(o['code'])]
                    if len(found) != 1:
                        problem('이동수업 시각', f'{o["code"]}: 실제 배치가 {len(found)}곳입니다. 한 곳이어야 합니다.', subject)
                        continue
                    slot = next(iter(found))
                    match = next((s for s in o['sections'] if s['id'] == section_id), None)
                    if match is None:
                        problem('분반 누락', o['code'] + ': 이 회차에 학생 분반이 없습니다.', subject, slot)
                        continue
                    teacher = str(match.get('teacher') or '')
                    room = match.get('room')
                    if match.get('subject') != subject or room != sec.get('room'):
                        problem('과목·교실', '현재 분반과 결과 원본의 과목 또는 교실이 다릅니다.', subject, slot)
                    hour = int(o.get('hour', -1))
                    if hour < 0 or hour >= len(sequence) or teacher != sequence[hour] or teacher not in registered:
                        problem('담당 교사', '이 회차의 교사가 입력한 담당 시수 순서와 다르거나 미등록입니다.', subject, slot)
                    own = codes.get((g, homes.get((g, home), {}).get(slot, '')))
                    if own is None or own.get('sync') != o.get('sync'):
                        problem('본반 시간 충돌', '학생 본반의 수업 시간과 배정 분반의 이동수업 시간이 다릅니다.', subject, slot)
                    if not room:
                        problem('교실 누락', '이동수업 교실이 없습니다.', subject, slot)
                    if teacher_cells:
                        cell = teacher_cells.get(teacher, {}).get(slot, '')
                        compact = f'{g}-{room} [{o["code"]}]'
                        old = f'{g}학년 {o["code"]} {room}분반'
                        short=re.search(r'(?<![0-9])'+re.escape(f'{g}-{room}')+r'(?![0-9])',cell)
                        if (compact not in cell and old not in cell and not short) or re.sub(r'\s', '', subject) not in re.sub(r'\s', '', cell):
                            problem('교사 시간표', f'{teacher} 시간표에 해당 분반·과목이 없습니다.', subject, slot, '7. 결과·내보내기 → 교사')
                    else:
                        unknown = True
                    observed[subject] += 1
                    schedule[slot].append(dict(subject=subject, teacher=teacher, room=f'{g}-{room}', kind='이동', wave=wid, section=section_id, code=o['code']))
            for wave in waves.values():
                if wave['grade'] == g and home in wave['participants']:
                    if not any(waves[w]['sync'] == wave['sync'] for w in assigned_waves):
                        problem('분반 배정 누락', wave['label'] + ': 개인 분반이 배정되지 않았습니다.')
            detached_subjects = {r['subject'] for r in detached.values() if r['grade'] == g and r['home'] == home}
            for subject in set(chosen):
                if subject not in elective_hours and subject not in normal[g, home]:
                    problem('선택과목 누락', '신청 과목에 해당하는 이동 분반 또는 본반 수업이 없습니다.', subject)
                requirements = {int(c['hours']) for c in term.get('courses', []) if int(c['grade']) == g and c['name'] == subject and int(c.get('semester', term['settings']['semester'])) == int(term['settings']['semester'])}
                if len(requirements) == 1:
                    planned = elective_hours[subject] if subject not in normal[g, home] or subject in detached_subjects else expected[subject]
                    target = next(iter(requirements))
                    if planned != target:
                        problem('선택 학점', f'시수 파일 {target}학점 / 개인 배정 {planned}학점', subject)
                else:
                    unknown = True
            if actual:
                for key in set(normal_teacher_hours[g, home]) | set(observed_normal_teachers):
                    planned, got = normal_teacher_hours[g, home][key], observed_normal_teachers[key]
                    if planned != got:
                        problem('교사별 담당 시수', f'{key[1]}: 입력 {planned}시간 / 실제 {got}시간', key[0], location='3. 학교 지정 과목 → 교사별 시수')
                for subject in sorted(set(expected) | set(observed)):
                    h, got = expected[subject], observed[subject]
                    report['courses'].append([promoted, name, label, subject, h, got, got-h, '일치' if h == got else '오류'])
                    if h != got:
                        problem('수업 시수', f'개인 예정 {h}학점 / 실제 {got}학점', subject, location='7. 결과·내보내기 → 학생')
                for slot, lessons in schedule.items():
                    if len(lessons) > 1:
                        problem('시간 중복', ' / '.join(f'{x["subject"]}({x["teacher"]})' for x in lessons), slot=slot)
                    if slot[1] > int(term['grade_periods'][str(g)][slot[0]]):
                        problem('수업시간 초과', '해당 학년의 마지막 교시 이후에 수업이 있습니다.', slot=slot)
            issues = report['details'][first:]
            for detail in issues:
                report['issues'].append(dict(student=sid, detail=f'{promoted} {name} · {detail[3]}: {detail[6]}', row=detail))
            status = '오류' if issues else '자료 부족' if unknown else '검증 통과' if actual else '입력 일치'
            total = sum(1 for lessons in schedule.values() for lesson in lessons if lesson['kind'] != '활동') if actual else None
            report['rows'].append([promoted, name, label, len(set(chosen)), sum(expected.values()), total,
                                   sum(len(v) > 1 for v in schedule.values()), len(issues), status])
            report['schedules'][sid] = {slot: lessons[0] for slot, lessons in schedule.items() if len(lessons) == 1}
    finally:
        if own_book:
            book.close()
    if actual and any(r[-1] == '자료 부족' for r in report['rows']):
        report['note'] += ' 일부 과목의 시수 기준 또는 교사 원본이 없어 해당 학생의 검증을 확정하지 않습니다.'
    return report


def write_student_timetable_audit(book, term, table, subjects):
    audit = student_timetable_audit(term, book, table, subjects)
    for name in ('학생별시간표검증', '학생검증상세', '학생과목별시수'):
        if name in book:
            book.remove(book[name])
    if not audit['available']:
        return audit
    for name, headers, rows in (
        ('학생별시간표검증', ['학번', '이름', '학급', '선택과목 수', '예정 학점', '실제 학점', '중복 시간', '문제 수', '판정'], audit['rows']),
        ('학생검증상세', ['학번', '이름', '학급', '문제', '시간', '과목', '원인', '수정 위치'], audit['details']),
        ('학생과목별시수', ['학번', '이름', '학급', '과목', '예정', '실제', '차이', '판정'], audit['courses'])):
        ws = book.create_sheet(name)
        ws.append(headers)
        for row in rows:
            ws.append(row)
        E = backend()
        E.style_sheet(ws)
        ws.freeze_panes = 'D2'
        ws.auto_filter.ref = ws.dimensions
        for col in ('A', 'B', 'C'):
            ws.column_dimensions[col].width = 13
        if name == '학생검증상세':
            ws.column_dimensions['G'].width = 65
            ws.column_dimensions['H'].width = 36
        elif name == '학생과목별시수':
            ws.column_dimensions['D'].width = 30
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                cell.alignment = Alignment(vertical='center', wrap_text=True)
    if audit['issues'] and '최종검증' in book:
        book['최종검증']['A1'] = '최종 사용 판정: 부적합(학생 개인 시간표 오류)'
        book['최종검증']['A3'] = '학생별시간표검증·학생검증상세 시트를 확인하세요.'
    return audit


def personal_schedules(term, result_path):
    audit = student_timetable_audit(term, result_path)
    if not audit['available']:
        raise ValueError(audit['note'])
    if audit['issues']:
        raise ValueError('학생 개인 시간표 검증 오류\n' + '\n'.join(i['detail'] for i in audit['issues'][:12]))
    return audit['schedules']


# 단계별 작업 화면. 기존 입력 위젯과 편성 엔진을 그대로 연결한다.
from PySide6.QtWidgets import QGroupBox, QFrame, QTabBar, QSplitter, QDialogButtonBox

# 입력 자료와 표시를 분리하는 공통 처리. 단독 실행 파일 안에 포함한다.
from PySide6.QtCore import QThread, Signal


def load_workbook(filename,*args,**kwargs):
    position=None
    if hasattr(filename,'tell'):
        position=filename.tell();filename.seek(0)
    try:
        with zipfile.ZipFile(filename) as archive:
            if len(archive.infolist())>50000 or sum(i.file_size for i in archive.infolist())>300*1024*1024:
                raise ValueError('엑셀의 압축 해제 크기가 너무 큽니다(300MB 제한).')
    finally:
        if position is not None:filename.seek(position)
    return _openpyxl_load_workbook(filename,*args,**kwargs)


def make_public_timetable_copy(path):
    path=Path(path);book=load_workbook(path)
    allowed={'반시간표','교사시간표','전체_반시간표','전체_교사시간표','프로그램 정보'}
    for name in list(book.sheetnames):
        if name not in allowed:del book[name]
    if not book.sheetnames:raise ValueError('공유할 학급·교사 시간표가 없습니다.')
    try:
        dest=path.with_name(path.stem+'_공유용.xlsx');backend().atomic_save(book,dest,False);return dest
    finally:book.close()


def wave_group(term,wave):
    if wave.get('choice_group'):return str(wave['choice_group'])
    blocks={c.get('block') or '선택' for c in term.get('courses',[]) if c.get('elective') and int(c['grade'])==int(wave['grade']) and c['name'] in {s['subject'] for s in wave['sections']}}
    return next(iter(blocks)) if len(blocks)==1 else '선택'


def ensure_choice_metadata(term):
    # 같은 원래 차수의 분리 표는 같은 번호, 서로 다른 본반 대상일 수 있다.
    originals={w['id']:copy.deepcopy(w) for w in term.get('waves',[])}
    for r in term.get('detached_fixed',[]):
        if r['wave_id'] not in originals:originals[r['wave_id']]=copy.deepcopy(r['wave'])
        else:originals[r['wave_id']]['participants']=sorted(set(originals[r['wave_id']]['participants'])|{r['home']})
    used=defaultdict(set);assigned={}
    for wid,w in originals.items():
        g=int(w['grade']);group=wave_group(term,w);homes=w['participants'];number=w.get('choice_no')
        if not number:number=next(n for n in range(1,101) if all(n not in used[g,group,int(c)] for c in homes))
        number=int(number);assigned[wid]=(group,number)
        for c in homes:used[g,group,int(c)].add(number)
    for w in term.get('waves',[]):w['choice_group'],w['choice_no']=assigned[w['id']]
    for r in term.get('detached_fixed',[]):
        group,number=assigned[r['wave_id']];r['choice_group']=group;r['choice_no']=number;r['wave']['choice_group']=group;r['wave']['choice_no']=number
    return term


def choice_requirements(term,source=None):
    result=copy.deepcopy(term.get('choice_rules',{}));source=source or {}
    for b in source.get('blocks',[]):
        if int(b['sem'])!=int(term['settings']['semester']):continue
        g=int(b['grade']);group=str(b.get('block') or '선택');key=f'{g}|{group}'
        hours={int(c['hours']) for c in term.get('courses',[]) if c.get('elective') and int(c['grade'])==g and (c.get('block') or '선택')==group}
        total=integer(b['credits'],'선택군 총 학점',1,60)
        count=total//next(iter(hours)) if len(hours)==1 and total%next(iter(hours))==0 else result.get(key,{}).get('count')
        result[key]=dict(grade=g,group=group,hours=total,count=count,source='시수 계산기')
    return result


def choice_structure_audit(term,source=None,require_rules=True):
    view=ensure_choice_metadata(copy.deepcopy(term));rules=choice_requirements(view,source);rows=[];issues=[];section_rows=[]
    by_home=defaultdict(list);counts=Counter();syncs=defaultdict(list)
    for w in view.get('waves',[]):
        issues.extend(wave_subject_issues(w))
        group=w['choice_group'];syncs[w['sync']].append(w)
        for home in w['participants']:by_home[int(w['grade']),int(home),group].append(('이동',w['choice_no'],int(w['hours']),w['label']))
        for sec in w['sections']:counts[int(w['grade']),sec['subject']]+=1
    for r in view.get('detached_fixed',[]):
        by_home[int(r['grade']),int(r['home']),r['choice_group']].append(('본반',r['choice_no'],int(r['wave']['hours']),r['subject']));counts[int(r['grade']),r['subject']]+=1
    for sync,waves in syncs.items():
        # 학점이 다른 학년 간 묶음은 공통 회차만 함께 움직입니다.
        occupied=set()
        for w in waves:
            homes={(int(w['grade']),int(c)) for c in w['participants']}
            if homes&occupied:issues.append(f'{w["grade"]}학년 {w["label"]}: 같은 본반이 동시 차수 두 곳에 참여합니다.')
            occupied|=homes
    keys=set(rules)|{f'{g}|{group}' for g,c,group in by_home}
    for key in sorted(keys):
        g,group=key.split('|',1);g=int(g);rule=rules.get(key,{})
        for home in range(1,int(view['settings']['class_counts'][str(g)])+1):
            lessons=by_home[g,home,group];moving=sum(k=='이동' for k,*_ in lessons);fixed=sum(k=='본반' for k,*_ in lessons);total=sum(h for k,n,h,label in lessons);numbers=[n for k,n,h,label in lessons]
            problems=[]
            if len(numbers)!=len(set(numbers)):problems.append('원래 차수 중복')
            if rule.get('count') is not None:
                n=int(rule['count'])
                if set(numbers)!=set(range(1,n+1)):problems.append(f'필수 1~{n}차 / 입력 '+','.join(map(str,sorted(numbers))))
            if rule.get('hours') is not None and total!=int(rule['hours']):problems.append(f'학점 {total}/{rule["hours"]}')
            if not rule and require_rules:problems.append('필수 차수·학점 기준 없음')
            status='오류' if problems else '충족' if rule else '기준 미확인'
            rows.append([f'{g}-{home}',group,rule.get('count'),moving,fixed,rule.get('hours'),total,status])
            if problems:issues.append(f'{g}-{home} {group}: '+' · '.join(problems))
    for c in view.get('courses',[]):
        if not c.get('elective'):continue
        actual=counts[int(c['grade']),c['name']];expected=c.get('sections')
        status='기준 미확인' if expected in (None,'') else '일치' if actual==int(expected) else '불일치'
        section_rows.append([c['grade'],c['name'],expected,actual,status])
        if status=='불일치':issues.append(f'{c["grade"]}학년 {c["name"]}: 개설 분반 기준 {expected}, 입력 {actual}')
    return dict(rows=rows,sections=section_rows,issues=issues,rules=rules)


def materialize_native_waves(term,table,subjects):
    meta=read_json_sheet(table,'연간이동구조',{});grouped={}
    for o in meta.get('occurrences',[]):grouped.setdefault(o['wave'],[]).append(o)
    if grouped:
        waves=[]
        for wid,occ in grouped.items():
            occ.sort(key=lambda o:int(o['hour']));first=occ[0];sections=[]
            for original in first['sections']:
                sec={k:copy.deepcopy(v) for k,v in original.items() if k!='teacher'};parts=[]
                for o in occ:
                    match=next((s for s in o['sections'] if s['id']==original['id']),None)
                    if match is None:raise ValueError('기존 이동수업의 분반 구성이 회차마다 다릅니다.')
                    name=match['teacher']
                    if parts and parts[-1]['teacher']==name:parts[-1]['hours']+=1
                    else:parts.append(dict(teacher=name,hours=1))
                sec['teachers']=parts;sec.setdefault('bucket',course_bucket(term,first['grade'],sec['subject']));sec.setdefault('allowed',first['participants']);sec['fixed']=None;sections.append(sec)
            waves.append(dict(id=wid,grade=first['grade'],label=meta.get('wave_labels',{}).get(wid,wid[:8]),hours=len(occ),participants=first['participants'],sync=str(first['sync']).rsplit(':',1)[0],sections=sections,imported=True))
        term['waves']=waves
    else:
        # 메타데이터가 없는 구버전은 원래 이동 행을 직접 보존한다.
        term['native_moves_preserved']=True
    return term


def student_identity_problem(st):
    try:
        if not str(st.get('id','')).strip() or not str(st.get('name','')).strip():return '학생 ID·이름이 필요합니다.'
        if not re.fullmatch(r'\d{4,5}',str(st.get('previous_id',''))) or not re.fullmatch(r'\d{4,5}',str(st.get('promoted_id',''))):return '진급 전·후 학번은 4~5자리 숫자가 필요합니다.'
        integer(st.get('grade'),'학년',2,3);integer(st.get('home'),'반',1,60);integer(st.get('number'),'번호',1,99)
    except ValueError as e:return str(e)
    return ''


def student_link_template(term,path,school='',year=None):
    book=Workbook();ws=book.active;ws.title='학생명단'
    ws.append(['학생ID','이름','진급 전 학번','진급 학번','학년','반','번호','선택과목(쉼표)'])
    for s in term.get('students',[]):ws.append([s['id'],s['name'],s['previous_id'],s['promoted_id'],s['grade'],s['home'],s['number'],', '.join(s.get('selections',{}).get(str(term['settings']['semester']),[]))])
    ws=book.create_sheet('수강배정');ws.append(['학생ID','분반ID'])
    for s in term.get('students',[]):
        for wid,sid in s.get('assignments',{}).items():ws.append([s['id'],sid])
    ws=book.create_sheet('현재수업분반');ws.append(['학년','차수','과목','수업반','허용 본반','분반ID'])
    for w in term['waves']:
        for s in w['sections']:ws.append([w['grade'],w['label'],s['subject'],f'{w["grade"]}-{s["room"]}',','.join(map(str,s.get('allowed',w['participants']))),s['id']])
    for r in term.get('detached_fixed',[]):ws.append([r['grade'],'본반 전환',r['subject'],f'{r["grade"]}-{r["home"]}',str(r['home']),r['section_id']])
    ws=book.create_sheet('작업정보');ws.append(['학교',school or term['settings'].get('school_name','')]);ws.append(['학년도',year or term['settings'].get('year')]);ws.append(['학기',term['settings']['semester']])
    for ws in book:
        ws.freeze_panes='B2'
        for c in ws[1]:c.fill=PatternFill('solid',fgColor='244A60');c.font=Font(color='FFFFFF',bold=True)
        for col in range(1,ws.max_column+1):ws.column_dimensions[__import__('openpyxl').utils.get_column_letter(col)].width=22 if col!=8 else 65
    backend().atomic_save(book,path,False);book.close()


def read_student_link_file(path,term,mapping=None):
    path=Path(path);sem=str(term['settings']['semester']);incoming=[]
    if path.suffix.lower() in ('.moveplan','.mban','.json'):
        data=json.loads(path.read_text(encoding='utf-8-sig'))
        if data.get('school') and data['school']!=term['settings'].get('school_name'):raise ValueError('학생 파일의 학교가 현재 작업과 다릅니다.')
        if data.get('year') and int(data['year'])!=int(term['settings']['year']):raise ValueError('학생 파일의 학년도가 다릅니다.')
        if data.get('format')=='mandu-moveplan':
            part=data.get('terms',{}).get(sem)
            if part is None:raise ValueError('현재 학기의 학생 자료가 없습니다.')
            incoming=copy.deepcopy(part.get('students',[]));incoming_waves=part.get('waves',[])
            current={s['id']:(w,s) for w in term['waves'] for s in w['sections']};current.update({r['section_id']:(dict(id=r['wave_id'],grade=r['grade'],hours=r['wave']['hours']),r['section']) for r in term.get('detached_fixed',[])})
            external={s['id']:(w,s) for w in incoming_waves for s in w['sections']}
            for st in incoming:
                assignments={}
                for wid,sid in st.get('assignments',{}).items():
                    if sid in current:target=current[sid]
                    elif sid in external:
                        ow,os=external[sid];candidates=[(w,s) for w,s in current.values() if int(w['grade'])==int(ow['grade']) and w['hours']==ow['hours'] and s['subject']==os['subject'] and s['room']==os['room'] and int(st['home']) in s.get('allowed',w.get('participants',[st['home']]))]
                        if len(candidates)!=1:raise ValueError(st['name']+': 기존 분반과 유일하게 연결되지 않습니다. 현재 양식의 분반ID로 연결하세요.')
                        target=candidates[0]
                    else:raise ValueError(st['name']+': 현재 표에 없는 분반ID입니다: '+str(sid))
                    assignments[target[0]['id']]=target[1]['id']
                st['assignments']=assignments
        elif 'moves' in data:
            incoming_waves,incoming=read_moveplan(path,int(sem),term)
        else:incoming=copy.deepcopy(data.get('students',[]))
    else:
        book=load_workbook(path,data_only=False)
        try:
            if '작업정보' in book:
                meta={r[0]:r[1] for r in book['작업정보'].iter_rows(values_only=True) if len(r)>1 and r[0]}
                for key,expected in [('학교',term['settings'].get('school_name')),('학년도',term['settings'].get('year')),('학기',int(sem))]:
                    if meta.get(key) not in (None,'') and str(meta[key])!=str(expected):raise ValueError(key+'가 현재 작업과 다릅니다.')
            mapping=mapping or {};ws=book[mapping.get('sheet','학생명단' if '학생명단' in book else book.sheetnames[0])];raw=list(ws.values);header=int(mapping.get('header',1))-1;heads=[str(x or '').strip() for x in raw[header]]
            aliases={'id':['학생ID','학생 ID','id'],'name':['이름','성명','학생명'],'previous_id':['진급 전 학번','진급전학번','이전학번'],'promoted_id':['진급 학번','진급학번','진급 후 학번','학번'],'grade':['학년','진급학년'],'home':['반','진급반','본반'],'number':['번호','진급번호'],'choices':['선택과목(쉼표)','선택과목','선택 과목']}
            columns={key:(mapping.get(key) if key in mapping else next((i for i,h in enumerate(heads) if h in names),None)) for key,names in aliases.items()}
            if any(columns[k] is None for k in ('name','previous_id','promoted_id','choices')):raise ValueError('열 연결이 필요합니다. 이름·진급 전/후 학번·선택과목 열을 선택하세요.')
            for n,row in enumerate(raw[header+1:],header+2):
                if not any(v not in (None,'') for v in row):continue
                def get(k):
                    idx=columns[k];value=row[idx] if idx is not None and idx<len(row) else ''
                    if isinstance(value,str) and value.startswith('='):raise ValueError(f'{n}행: 수식은 값으로 붙여넣으세요.')
                    return str(int(value)) if isinstance(value,(int,float)) else str(value or '').strip()
                st={k:get(k) for k in ('id','name','previous_id','promoted_id','grade','home','number')};st['id']=st['id'] or st['promoted_id']
                if mapping.get('from_id') and (not st['grade'] or not st['home'] or not st['number']):
                    v=st['promoted_id']
                    if re.fullmatch(r'\d{4,5}',v):st['grade'],st['home'],st['number']=v[0],v[1:-2],v[-2:]
                for k in ('grade','home','number'):st[k]=integer(st[k],f'{n}행 {k}',1,99)
                st['selections']={sem:[x.strip() for x in re.split(r'[,;\n]',get('choices')) if x.strip()]};st['assignments']={};incoming.append(st)
            if '수강배정' in book:
                by_id={s['id']:s for s in incoming};section_wave={s['id']:w['id'] for w in term['waves'] for s in w['sections']};section_wave.update({r['section_id']:r['wave_id'] for r in term.get('detached_fixed',[])})
                for r in list(book['수강배정'].values)[1:]:
                    if not any(r):continue
                    sid,section=str(r[0] or '').strip(),str(r[1] or '').strip()
                    if sid not in by_id or section not in section_wave:raise ValueError('수강배정의 학생ID 또는 분반ID가 현재 자료에 없습니다.')
                    wid=section_wave[section]
                    if wid in by_id[sid]['assignments']:raise ValueError('한 학생의 같은 차수 배정이 중복됩니다.')
                    by_id[sid]['assignments'][wid]=section
        finally:book.close()
    if not incoming:raise ValueError('학생 자료가 없습니다.')
    if path.suffix.lower()=='.mban':
        current={s['id']:(w,s) for w in term['waves'] for s in w['sections']};current.update({r['section_id']:(dict(id=r['wave_id'],grade=r['grade'],hours=r['wave']['hours']),r['section']) for r in term.get('detached_fixed',[])})
        external={s['id']:(w,s) for w in incoming_waves for s in w['sections']}
        for st in incoming:
            mapped={}
            for wid,sid in st.get('assignments',{}).items():
                if sid in current:target=current[sid]
                else:
                    ow,os=external[sid];matches=[(w,s) for w,s in current.values() if w['grade']==ow['grade'] and w['hours']==ow['hours'] and s['subject']==os['subject'] and s['room']==os['room'] and int(st['home']) in s.get('allowed',w.get('participants',[st['home']]))]
                    if len(matches)!=1:raise ValueError(st['name']+': 기존 분반을 유일하게 연결할 수 없습니다. 학생 연결 엑셀의 현재 분반ID로 지정하세요.')
                    target=matches[0]
                mapped[target[0]['id']]=target[1]['id']
            st['assignments']=mapped
    for st in incoming:
        error=student_identity_problem(st)
        if error:raise ValueError(str(st.get('name',''))+': '+error)
        st['id']=str(st['id']);st['grade']=int(st['grade']);st['home']=int(st['home']);st['number']=int(st['number']);st.setdefault('assignments',{})
    return incoming


def student_link_plan(term,students,table,result_path,seconds=15):
    proposed=copy.deepcopy(term);ids=set();numbers=set();promoted=set()
    for st in students:
        if st['id'] in ids or str(st['promoted_id']) in promoted or (st['grade'],st['home'],st['number']) in numbers:raise ValueError('학생ID·진급 학번·반 번호가 중복됩니다.')
        ids.add(st['id']);promoted.add(str(st['promoted_id']));numbers.add((st['grade'],st['home'],st['number']))
    positions=occurrence_positions(table);meta=read_json_sheet(table,'연간이동구조',{});times=defaultdict(set)
    for o in meta.get('occurrences',[]):
        if o['id'] not in positions:raise ValueError('완성 시간표의 이동 회차 위치가 없습니다.')
        times[o['wave']].add(tuple(positions[o['id']]))
    waves={w['id']:w for w in proposed['waves']};sections={s['id']:(w,s) for w in proposed['waves'] for s in w['sections']};detached={r['section_id']:r for r in proposed.get('detached_fixed',[])}
    model=cp.CpModel();assumption_labels={};variables={};capacity=defaultdict(list);preassigned=defaultdict(int);grades={s['grade'] for s in students};others=[s for s in proposed['students'] if int(s['grade']) not in grades]
    sem=str(term['settings']['semester'])
    for i,st in enumerate(students):
        flag=model.NewBoolVar(f'student_condition_{i}');model.AddAssumption(flag);assumption_labels[flag.Index()]=f'{st["promoted_id"]} {st["name"]}: '+', '.join(st.get('selections',{}).get(sem,[]))
        chosen=set(st.get('selections',{}).get(sem,[]));common={c['name'] for c in term['courses'] if not c['elective'] and int(c['grade'])==st['grade']};fixed={r['subject']:r for r in detached.values() if r['grade']==st['grade'] and r['home']==st['home']}
        for name in chosen&set(fixed):st['assignments'][fixed[name]['wave_id']]=fixed[name]['section_id']
        slots=defaultdict(list);perwave=defaultdict(list);perchoice=defaultdict(list)
        for sid,(w,s) in sections.items():
            if w['grade']!=st['grade'] or st['home'] not in s.get('allowed',w['participants']) or s['subject'] not in chosen:continue
            var=model.NewBoolVar(f'st{i}_{sid}');variables[i,sid]=var;perwave[w['id']].append(var);perchoice[s['subject']].append(var);capacity[sid].append(var)
            for slot in times[w['id']]:slots[slot].append(var)
        for wid,sid in st.get('assignments',{}).items():
            if sid in detached:continue
            if (i,sid) not in variables or sections[sid][0]['id']!=wid:raise ValueError(st['name']+': 기존 배정이 현재 선택·허용 본반과 맞지 않습니다.')
            model.Add(variables[i,sid]==1).OnlyEnforceIf(flag)
        for name in chosen-common-set(fixed):
            if not perchoice[name]:raise ValueError(st['name']+': '+name+'의 가능한 분반이 없습니다.')
            model.Add(sum(perchoice[name])==1).OnlyEnforceIf(flag)
        for wid,w in waves.items():
            if w['grade']==st['grade'] and st['home'] in w['participants']:model.Add(sum(perwave[wid])==1).OnlyEnforceIf(flag)
        for vals in slots.values():model.Add(sum(vals)<=1).OnlyEnforceIf(flag)
    unknown=[]
    for sid,vals in capacity.items():
        cap=sections[sid][1].get('capacity')
        if cap is not None:
            condition=model.NewBoolVar('capacity_'+sid);model.AddAssumption(condition);assumption_labels[condition.Index()]=sections[sid][1]['subject']+' '+f'{sections[sid][0]["grade"]}-{sections[sid][1]["room"]} 정원 {cap}';model.Add(sum(vals)<=integer(cap,'분반 정원',1,1000)).OnlyEnforceIf(condition)
        else:unknown.append(sid)
    solver=cp.CpSolver();solver.parameters.max_time_in_seconds=seconds;solver.parameters.num_search_workers=1;status=solver.Solve(model)
    if status not in (cp.FEASIBLE,cp.OPTIMAL):
        detail='\n'.join(assumption_labels.get(int(i),str(i)) for i in solver.SufficientAssumptionsForInfeasibility()[:12]) if status==cp.INFEASIBLE else ''
        raise ValueError(('현재 시간표에 학생의 선택·분반·정원을 함께 맞출 수 없습니다.' if status==cp.INFEASIBLE else '학생 분반 연결을 제한 시간에 찾지 못했습니다.')+'\n'+detail+'\n시간표는 변경하지 않았습니다. 표시한 학생의 최종 분반·정원을 확인하세요.')
    for (i,sid),var in variables.items():
        if solver.Value(var):students[i]['assignments'][sections[sid][0]['id']]=sid
    proposed['students']=others+students;validate_moves(proposed)
    a,b=decode_books(proposed)
    try:audit=student_timetable_audit(proposed,result_path,table,b)
    finally:a.close();b.close()
    if audit['issues']:raise ValueError('학생 연결 검증 오류\n'+'\n'.join(i['detail'] for i in audit['issues'][:12]))
    return proposed,audit,dict(unknown_capacity=len(unknown),students=len(students),grades=sorted(grades))


def compact_result_display(book):
    for name in ('반시간표','전체_반시간표'):
        if name not in book:continue
        for row in book[name]:
            for cell in row[1:]:
                text=str(cell.value or '');m=re.fullmatch(r'[^\n]*\[([A-Z]+)\]\n\d+분반',text)
                if m:cell.value=m[1]
    for name in ('교사시간표','전체_교사시간표'):
        if name not in book:continue
        for row in book[name]:
            for cell in row[1:]:
                text=str(cell.value or '');m=re.fullmatch(r'(\d+)-(\d+)\s*\[[A-Z]+\]\n(.+)',text,re.S) or re.fullmatch(r'(\d+)학년\s+[A-Z]+\s+(\d+)분반\n(.+)',text,re.S)
                if m:cell.value=(f'{m[1]}-{m[2]} {m[3]}' if name=='교사시간표' else f'{m[3]}\n{m[1]}-{m[2]}')
    return book


class SectionInputDialog(QDialog):
    def __init__(self,owner,term,wave,section):
        super().__init__(owner);self.owner=owner;self.term=term;self.wave=wave;self.section=copy.deepcopy(section);self.setWindowTitle('과목·교사 입력');v=QVBoxLayout(self);form=QFormLayout();v.addLayout(form)
        self.extra_ids=teacher_extra_ids(term['roster'],term['extras'].get(self.section['id'],[]))
        self.subject=QComboBox();self.subject.addItem('과목 선택','')
        courses=[c for c in term['courses'] if c['grade']==wave['grade'] and c.get('elective') and c['hours']==wave['hours']]
        for c in courses:self.subject.addItem(c['name'],c['bucket'])
        self.subject.setCurrentIndex(max(0,self.subject.findText(section.get('subject',''))));form.addRow('과목',self.subject)
        self.fixed=QSpinBox();self.fixed.setRange(0,term['settings']['class_counts'][str(wave['grade'])]);self.fixed.setSpecialValueText('이동수업');self.fixed.setValue(section.get('fixed') or 0);form.addRow('본반 전원 수강 시 해당 반',self.fixed)
        self.capacity=QSpinBox();self.capacity.setRange(0,1000);self.capacity.setSpecialValueText('정원 미확인');self.capacity.setValue(section.get('capacity') or 0);form.addRow('분반 정원',self.capacity)
        self.allowed=QLineEdit(','.join(map(str,section.get('allowed',wave['participants']))));form.addRow('수강 허용 본반',self.allowed)
        form.addRow('',ui_note('참여 본반 안에서 1,2 또는 1~4로 입력합니다. 기존 제한은 유지하며 이 칸에서 직접 바꿀 수 있습니다.'))
        self.staff=table(['담당 교사','시수'],[230,80]);v.addWidget(self.staff);v.addWidget(ui_row(btn('교사 추가',self.add_staff),btn('선택 교사 줄 삭제',self.remove_staff),btn('다른 교과 교사 추가',self.extra),None))
        self.total=ui_note('담당은 비워 두고 나중에 전체 자동 배정할 수 있습니다.');v.addWidget(self.total)
        buttons=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);buttons.accepted.connect(lambda:owner.guarded(self.apply));buttons.rejected.connect(self.reject);buttons.button(QDialogButtonBox.Cancel).setText('취소');v.addWidget(buttons);self.subject.currentIndexChanged.connect(self.refresh_staff)
        for p in section.get('teachers',[]):self.add_staff(p)
        self.resize(560,510)
    def names(self):return teachers_for(self.subject.currentText(),self.subject.currentData() or '',self.term['roster'],self.extra_ids)
    def refresh_staff(self,*args):
        for r in range(self.staff.rowCount()):
            b=self.staff.cellWidget(r,0);old=b.currentText();b.clear();b.addItem('');b.addItems(self.names());b.setCurrentIndex(max(0,b.findText(old)))
    def add_staff(self,part=None):
        part=part if isinstance(part,dict) else {};r=self.staff.rowCount();self.staff.insertRow(r);b=QComboBox();b.setEditable(True);b.addItem('');b.addItems(self.names());b.setCurrentText(part.get('teacher',''));self.staff.setCellWidget(r,0,b);self.staff.setCellWidget(r,1,spin(1,self.wave['hours'],part.get('hours',1)))
    def remove_staff(self):
        if self.staff.currentRow()>=0:self.staff.removeRow(self.staff.currentRow())
    def extra(self):
        names=[t['name'] for t in self.term['roster'] if t.get('name') and t['name'] not in self.names()]
        if not names:return
        name,ok=QInputDialog.getItem(self,'다른 교과 허용','등록된 교사',names,0,False)
        if ok:
            ident=next(t['id'] for t in self.term['roster'] if t['name']==name)
            if ident not in self.extra_ids:self.extra_ids.append(ident)
            self.refresh_staff()
    def apply(self):
        if not self.subject.currentData():raise ValueError('개설 과목을 선택하세요.')
        allowed=parse_home_list(self.allowed.text(),self.term['settings']['class_counts'][str(self.wave['grade'])])
        if not set(allowed)<=set(self.wave['participants']):raise ValueError('수강 허용 본반은 이 차수의 참여 본반 안에서 지정하세요.')
        if self.fixed.value() and self.fixed.value() not in allowed:raise ValueError('본반 전원 수강으로 지정한 반을 수강 허용 본반에 포함하세요.')
        parts=[]
        for r in range(self.staff.rowCount()):
            name=self.staff.cellWidget(r,0).currentText().strip()
            if name not in self.names():raise ValueError('해당 교과에서 허용한 등록 교사를 선택하세요.')
            parts.append(dict(teacher=name,hours=self.staff.cellWidget(r,1).value()))
        if parts and sum(p['hours'] for p in parts)!=self.wave['hours']:raise ValueError('교사별 시수 합계가 과목 학점과 다릅니다.')
        self.section.update(subject=self.subject.currentText(),bucket=self.subject.currentData(),teachers=parts,fixed=self.fixed.value() or None,allowed=allowed)
        if self.capacity.value():self.section['capacity']=self.capacity.value()
        else:self.section.pop('capacity',None)
        self.term['extras'][self.section['id']]=list(self.extra_ids)
        self.accept()


class MovementSyncNames:
    """화면의 이름과 기존 동시 편성 ID를 분리한다. ID는 표시하지 않는다."""
    independent='독립 배치'
    def __init__(self,waves):
        self.names={};self.keys={};self.pasted={};self.refresh(waves)
    @staticmethod
    def friendly(text):
        text=str(text or '').strip()
        return text if 0<len(text)<=32 and re.search('[가-힣]',text) and ':' not in text and text!=MovementSyncNames.independent and not re.fullmatch(r'연결\s*\d+',text) else ''
    def register(self,key,label=''):
        if key in self.names:return key
        label=self.friendly(label)
        if not label:
            n=1
            while f'동시수업 {n}' in self.keys:n+=1
            label=f'동시수업 {n}'
        original=label;n=2
        while label in self.keys:label=f'{original} ({n})';n+=1
        self.names[key]=label;self.keys[label]=key;return key
    def refresh(self,waves):
        self.waves=waves;groups=defaultdict(list)
        for wave in waves:groups[wave['sync']].append(wave)
        for key,group in groups.items():
            label=next((self.friendly(w.get('sync_label')) for w in group if self.friendly(w.get('sync_label'))),'')
            label=label or self.friendly(key)
            if len(group)>1 or label:self.register(key,label)
    def name(self,key):return self.names.get(key,self.independent)
    def new_group(self):return self.register(uid())
    def resolve(self,text,wid,original=None):
        text=str(text or '').strip();original=original if isinstance(original,dict) else {}
        if original.get('key') and text==original.get('label'):return original['key']
        if not text or text in (self.independent,'묶음 없음','따로 배치'):
            # 기존 묶음의 ID가 대표 행 ID인 경우에도 그 행을 실제로 분리한다.
            return uid() if wid in self.names or any(w['id']!=wid and w['sync']==wid for w in self.waves) else wid
        if text in self.keys:return self.keys[text]
        if text in self.pasted:return self.pasted[text]
        known={w['sync'] for w in self.waves}
        # 구버전 표를 붙여넣어도 코드는 내부에서만 보존하고 한글 이름을 붙인다.
        key=text if text in known or re.fullmatch(r'[0-9a-fA-F-]{24,}',text) or ':' in text else uid()
        self.register(key,text);self.pasted[text]=key;return key


class MovementSyncDelegate(QStyledItemDelegate):
    def __init__(self,dialog):super().__init__(dialog.grid);self.dialog=dialog
    def createEditor(self,parent,option,index):
        editor=QComboBox(parent);editor.addItems([MovementSyncNames.independent]+list(self.dialog.sync_names.keys));return editor
    def setEditorData(self,editor,index):editor.setCurrentIndex(max(0,editor.findText(str(index.data() or ''))))
    def setModelData(self,editor,model,index):
        text=editor.currentText();model.setData(index,text,Qt.EditRole)
        model.setData(index,QColor('#f1f5f9' if text==MovementSyncNames.independent else '#dceef8'),Qt.BackgroundRole)
        model.setData(index,'다른 행과 따로 배치합니다.' if text==MovementSyncNames.independent else '같은 이름을 선택한 행을 같은 교시에 배치합니다.',Qt.ToolTipRole)


class MovementEditorDialog(QDialog):
    def __init__(self,owner):
        super().__init__(owner);self.owner=owner;self.term=ensure_choice_metadata(copy.deepcopy(owner.term));self.source=owner.annual.get('sisu_source',{});self.rules=choice_requirements(self.term,self.source);self.waves=self.term['waves'];self.active=None;self.loading_editor=False;self.sync_names=MovementSyncNames(self.waves);self.setWindowTitle('선택과목 수업표 직접 편집');v=QVBoxLayout(self)
        self.grade=QComboBox();[self.grade.addItem(f'{g}학년',g) for g in (2,3)];self.group=QComboBox();self.expected=spin(0,20,0);self.hours=spin(0,60,0)
        v.addWidget(ui_row(QLabel('학년'),self.grade,QLabel('선택군'),self.group,QLabel('필수 차수'),self.expected,QLabel('선택 총 학점'),self.hours,None))
        v.addWidget(ui_note('같은 행의 과목은 자동으로 동시에 수업합니다(3학점 = 주 3회). 과목·동시수업 칸을 두 번 눌러 입력하거나 선택하세요.'))
        v.addWidget(ui_row(btn('차수 추가',self.add_wave),btn('선택 차수 분리·복사',self.clone_wave),btn('선택 행 삭제',self.remove_wave),btn('수업반 열 추가',self.add_room),btn('표 붙여넣기',self.paste),None))
        self.grid=QTableWidget();self.grid.setWordWrap(True);self.grid.setTextElideMode(Qt.ElideNone);self.grid.setSelectionMode(QAbstractItemView.ExtendedSelection);v.addWidget(self.grid,1);self.grid.cellDoubleClicked.connect(lambda r,c:owner.guarded(lambda:self.edit_cell(r,c)))
        self.sync_delegate=MovementSyncDelegate(self);self.grid.setItemDelegateForColumn(3,self.sync_delegate)
        self.grid.setToolTip('과목 칸: 두 번 눌러 입력. 다른 행과 동시수업: 목록에서 선택. 붙여넣기 순서: 차수, 학점, 참여 본반, 동시수업 이름, 수업반별 과목.')
        v.addWidget(ui_row(btn('선택 행 동시수업 묶기',lambda:owner.guarded(self.link_selected_rows)),btn('선택 행 독립 배치',lambda:owner.guarded(self.unlink_selected_rows)),None))
        self.note=ui_note('독립 배치 = 이 행을 다른 행과 따로 배치합니다. 같은 동시수업 이름 = 서로 다른 행을 같은 교시에 묶습니다. 다른 학년도 같은 이름을 선택할 수 있습니다.');v.addWidget(self.note)
        self.drop_students=QCheckBox('수업 구조 변경 시 대상 학년 학생 연결 초기화');self.drop_students.setChecked(False);self.drop_students.setVisible(bool(self.term['students']));v.addWidget(self.drop_students)
        buttons=QDialogButtonBox(QDialogButtonBox.Apply|QDialogButtonBox.Cancel);buttons.button(QDialogButtonBox.Apply).setText('검사하고 수업표 적용');buttons.button(QDialogButtonBox.Apply).clicked.connect(lambda:owner.guarded(self.apply));buttons.rejected.connect(self.reject);buttons.button(QDialogButtonBox.Cancel).setText('취소');v.addWidget(buttons)
        self.grade.currentIndexChanged.connect(self.change_grade);self.group.currentIndexChanged.connect(self.change_group);self.change_grade();self.resize(1160,720)
    def change_grade(self,*args):
        if self.active:self.collect()
        g=self.grade.currentData();groups=sorted({c.get('block') or '선택' for c in self.term['courses'] if c.get('elective') and c['grade']==g}|{w['choice_group'] for w in self.waves if w['grade']==g}) or ['선택']
        self.loading_editor=True;self.group.clear();self.group.addItems(groups);self.loading_editor=False;self.active=None;self.change_group()
    def change_group(self,*args):
        if self.loading_editor:return
        if self.active:self.collect()
        self.active=(self.grade.currentData(),self.group.currentText());g,group=self.active;rule=self.rules.get(f'{g}|{group}',{});self.expected.setValue(int(rule.get('count') or 0));self.hours.setValue(int(rule.get('hours') or 0));locked=rule.get('source')=='시수 계산기';self.expected.setEnabled(not locked or rule.get('count') is None);self.hours.setEnabled(not locked);self.render()
    def selected(self):return [w for w in self.waves if (w['grade'],w['choice_group'])==self.active]
    def render(self):
        self.sync_names.refresh(self.waves)
        waves=self.selected();g,group=self.active;rooms=max([self.term['settings']['class_counts'][str(g)]]+[s['room'] for w in waves for s in w['sections']]);self.grid.clear();self.grid.setColumnCount(4+rooms);self.grid.setHorizontalHeaderLabels(['차수 번호','주당 시수\n(학점)','참여 본반','다른 행과 동시수업']+[f'{g}-{n}' for n in range(1,rooms+1)]);self.grid.setRowCount(len(waves))
        self.grid.horizontalHeaderItem(2).setToolTip('이 차수에 참여하는 학생들의 본반입니다. 1,2 또는 1~8로 입력합니다. 오른쪽 열은 수업 교실입니다.')
        self.grid.horizontalHeaderItem(3).setToolTip('기본값은 독립 배치입니다. 같은 행 안의 과목에는 별도 설정이 필요하지 않습니다. 서로 다른 행을 함께 배치할 때만 같은 이름을 선택하세요.')
        for r,w in enumerate(waves):
            display=self.sync_names.name(w['sync'])
            for c,val in enumerate([w['choice_no'],w['hours'],','.join(map(str,w['participants'])),display]):self.grid.setItem(r,c,item(val))
            cell=self.grid.item(r,3);cell.setData(Qt.UserRole,dict(key=w['sync'],label=display))
            members=[f'{x["grade"]}학년 {x["choice_group"]} {x["choice_no"]}차 · 본반 {compact_homes(x["participants"])}' for x in self.waves if x['sync']==w['sync']]
            cell.setToolTip('다른 행과 따로 배치합니다. 같은 행의 분반은 동시에 수업합니다.' if display==self.sync_names.independent else '같은 시간에 배치하는 행:\n'+'\n'.join(members))
            cell.setBackground(QColor('#f1f5f9' if display==self.sync_names.independent else '#dceef8'))
            self.grid.item(r,0).setData(Qt.UserRole,w['id']);self.grid.setRowHeight(r,83)
            for sec in w['sections']:
                cell=item(self.cell_text(sec));cell.setData(Qt.UserRole,copy.deepcopy(sec));self.grid.setItem(r,sec['room']+3,cell)
        for c,width in enumerate([78,88,125,180]+[145]*rooms):self.grid.setColumnWidth(c,width)
        self.grid.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive);self.grid.verticalHeader().setDefaultSectionSize(83)
    @staticmethod
    def cell_text(sec):return sec['subject']+(' ★본반'+str(sec['fixed']) if sec.get('fixed') else '')+('\n'+' + '.join(f'{p["teacher"]}:{p["hours"]}' for p in sec.get('teachers',[])) if sec.get('teachers') else '')
    def collect(self):
        if not self.active:return
        g,group=self.active;current=[];old={w['id']:w for w in self.selected()}
        def text(r,c):return self.grid.item(r,c).text().strip() if self.grid.item(r,c) else ''
        for r in range(self.grid.rowCount()):
            wid=self.grid.item(r,0).data(Qt.UserRole) if self.grid.item(r,0) else None;wid=wid or uid();number=integer(text(r,0),'차수 번호',1,20);hours=integer(text(r,1),'학점',1,5);homes=parse_home_list(text(r,2),self.term['settings']['class_counts'][str(g)]);cell=self.grid.item(r,3);sync=self.sync_names.resolve(text(r,3),wid,cell.data(Qt.UserRole) if cell else None);display=self.sync_names.name(sync)
            wave=copy.deepcopy(old.get(wid,{}));wave.update(id=wid,grade=g,choice_group=group,choice_no=number,label=f'{group} {number}차',hours=hours,participants=homes,sync=sync,sync_label='' if display==self.sync_names.independent else display,sections=[],imported=False)
            if cell:cell.setData(Qt.UserRole,dict(key=sync,label=text(r,3)))
            for c in range(4,self.grid.columnCount()):
                val=text(r,c)
                if not val:continue
                cell=self.grid.item(r,c);sec=copy.deepcopy(cell.data(Qt.UserRole) or {});subject=val.split('\n')[0].split(' ★')[0]
                match=next((x for x in self.term['courses'] if x['grade']==g and x['name']==subject and x.get('elective') and x['hours']==hours),None)
                if not match:raise ValueError(f'{r+1}행 {g}-{c-3}: 현재 학년·학점의 선택과목이 아닙니다: {subject}')
                if sec.get('subject')!=subject:sec['teachers']=[]
                allowed=[home for home in sec.get('allowed',homes) if home in homes]
                if not allowed:raise ValueError(f'{r+1}행 {g}-{c-3}: 수강 허용 본반이 참여 본반에 없습니다. 과목 칸을 두 번 눌러 허용 본반을 지정하세요.')
                sec.update(id=sec.get('id') or uid(),subject=subject,bucket=match['bucket'],room=c-3,allowed=allowed)
                sec.setdefault('teachers',[]);sec.setdefault('fixed',None);wave['sections'].append(sec)
            current.append(wave)
        self.waves=[w for w in self.waves if (w['grade'],w['choice_group'])!=self.active]+current
        self.sync_names.refresh(self.waves)
        key=f'{g}|{group}';self.rules[key]=dict(grade=g,group=group,count=self.expected.value() or None,hours=self.hours.value() or None,source=self.rules.get(key,{}).get('source','수동 기준'))
    def add_wave(self):
        self.collect();g,group=self.active;n=max([w['choice_no'] for w in self.selected()]+[0])+1;hours=next((c['hours'] for c in self.term['courses'] if c['grade']==g and (c.get('block') or '선택')==group),3);wid=uid();self.waves.append(dict(id=wid,grade=g,choice_group=group,choice_no=n,label=f'{group} {n}차',hours=hours,participants=list(range(1,self.term['settings']['class_counts'][str(g)]+1)),sync=wid,sections=[],imported=False));self.render()
    def clone_wave(self):
        r=self.grid.currentRow();self.collect()
        if r<0:raise ValueError('분리할 행을 선택하세요.')
        w=copy.deepcopy(self.selected()[r]);w['id']=uid();w['sync']=w['id'];w.pop('sync_label',None)
        for sec in w['sections']:sec['id']=uid();sec['teachers']=[]
        self.waves.append(w);self.render();self.note.setText('복사한 행의 참여 본반을 나누세요. 원래 차수 번호는 같습니다. 분반·교사 구성은 새로 확인합니다.')
    def chosen_rows(self):
        rows=sorted({index.row() for index in self.grid.selectedIndexes()})
        if not rows:raise ValueError('동시수업 조건을 바꿀 행의 칸을 선택하세요.')
        return rows
    def link_selected_rows(self):
        rows=self.chosen_rows();occupied=set()
        for r in rows:
            homes=set(parse_home_list(self.grid.item(r,2).text(),self.term['settings']['class_counts'][str(self.active[0])]))
            if homes&occupied:raise ValueError('같은 본반이 겹치는 행은 동시수업으로 묶을 수 없습니다. 참여 본반을 먼저 나누세요.')
            occupied|=homes
        key=self.sync_names.new_group()
        for r in rows:
            if not self.grid.item(r,3):self.grid.setItem(r,3,item(''))
            cell=self.grid.item(r,3);cell.setText(self.sync_names.name(key));cell.setBackground(QColor('#dceef8'));cell.setToolTip('같은 이름을 선택한 행을 같은 교시에 배치합니다.')
        self.note.setText(self.sync_names.name(key)+'으로 지정했습니다. 다른 학년·선택군에서도 같은 이름을 고르면 함께 배치합니다. 적용 전에는 저장되지 않습니다.')
    def unlink_selected_rows(self):
        for r in self.chosen_rows():
            if not self.grid.item(r,3):self.grid.setItem(r,3,item(''))
            cell=self.grid.item(r,3);cell.setText(self.sync_names.independent);cell.setBackground(QColor('#f1f5f9'));cell.setToolTip('다른 행과 따로 배치합니다. 같은 행의 분반은 동시에 수업합니다.')
    def remove_wave(self):
        r=self.grid.currentRow()
        if r<0:return
        self.collect();wid=self.selected()[r]['id'];self.waves=[w for w in self.waves if w['id']!=wid];self.render()
    def add_room(self):
        n=self.grid.columnCount();self.grid.insertColumn(n);self.grid.setHorizontalHeaderItem(n,QTableWidgetItem(f'{self.active[0]}-{n-3}'));self.grid.setColumnWidth(n,145)
    def paste(self):
        values=[r.split('\t') for r in QApplication.clipboard().text().strip().splitlines()]
        if not values:return
        r=max(0,self.grid.currentRow());c=max(0,self.grid.currentColumn())
        for i,row in enumerate(values):
            while self.grid.rowCount()<=r+i:self.grid.insertRow(self.grid.rowCount())
            while self.grid.columnCount()<c+len(row):self.add_room()
            for j,v in enumerate(row):
                previous=self.grid.item(r+i,c+j);cell=item(v)
                if previous and v.strip():cell.setData(Qt.UserRole,copy.deepcopy(previous.data(Qt.UserRole)))
                if c+j==0 and not cell.data(Qt.UserRole):cell.setData(Qt.UserRole,uid())
                if c+j==3:
                    first=self.grid.item(r+i,0);wid=first.data(Qt.UserRole) if first else None;wid=wid or uid()
                    key=self.sync_names.resolve(v,wid,previous.data(Qt.UserRole) if previous else None);display=self.sync_names.name(key);cell.setText(display);cell.setData(Qt.UserRole,dict(key=key,label=display))
                self.grid.setItem(r+i,c+j,cell)
    def edit_cell(self,r,c):
        if c<4:return
        # 다른 행이 입력 중이어도 선택한 칸을 편집할 수 있습니다.
        g,group=self.active;hours=integer(self.grid.item(r,1).text(),'학점',1,5);homes=parse_home_list(self.grid.item(r,2).text(),self.term['settings']['class_counts'][str(g)]);cell=self.grid.item(r,c);sec=copy.deepcopy(cell.data(Qt.UserRole) or {}) if cell else {};sec.setdefault('id',uid());sec.setdefault('room',c-3);sec.setdefault('allowed',homes);sec.setdefault('teachers',[])
        dialog=SectionInputDialog(self.owner,self.term,dict(grade=g,hours=hours,participants=homes),sec)
        if dialog.exec():
            val=item(self.cell_text(dialog.section));val.setData(Qt.UserRole,dialog.section);self.grid.setItem(r,c,val)
    def apply(self):
        self.collect();self.term['waves']=self.waves;self.term['choice_rules']=self.rules
        if self.drop_students.isChecked():self.term['students']=[]
        # 현재 남아 있는 분리 수업은 원래 차수에 합쳐 검증한다.
        validate_moves(self.term,require_teachers=False);audit=choice_structure_audit(self.term,self.source)
        active_view=copy.deepcopy(self.term);g,group=self.active;active_view['waves']=[w for w in active_view['waves'] if (w['grade'],w['choice_group'])==(g,group)];active_view['courses']=[c for c in active_view['courses'] if c['grade']==g and (c.get('block') or '선택')==group];active_view['choice_rules']={k:v for k,v in self.rules.items() if k==f'{g}|{group}'};active_view['detached_fixed']=[r for r in active_view.get('detached_fixed',[]) if r['grade']==g and r.get('choice_group',wave_group(self.term,r['wave']))==group];source=copy.deepcopy(self.source);source['blocks']=[b for b in source.get('blocks',[]) if int(b['grade'])==g and (b.get('block') or '선택')==group];local=choice_structure_audit(active_view,source)
        if local['issues']:raise ValueError('현재 선택군 수업표 검증\n'+'\n'.join(local['issues'][:18]))
        self.accept()


def parse_home_list(text,maximum):
    values=[]
    for part in re.split(r'[,;\s]+',str(text).strip()):
        if not part:continue
        if '~' in part or '-' in part:
            bounds=re.split(r'[~-]',part)
            if len(bounds)!=2:raise ValueError('참여 본반은 1,2 또는 1~8 형식입니다.')
            a,b=[integer(x,'참여 반',1,maximum) for x in bounds]
            if a>b:raise ValueError('참여 반 범위가 거꾸로입니다.')
            values.extend(range(a,b+1))
        else:values.append(integer(part,'참여 반',1,maximum))
    if not values or len(values)!=len(set(values)):raise ValueError('참여 본반이 비었거나 중복됩니다.')
    return sorted(values)


class StudentColumnsDialog(QDialog):
    def __init__(self,owner,path):
        super().__init__(owner);self.setWindowTitle('학생 엑셀 열 연결');self.path=path;v=QVBoxLayout(self);form=QFormLayout();v.addLayout(form);book=load_workbook(path,read_only=True,data_only=True);self.samples={ws.title:[list(r) for r in ws.iter_rows(max_row=20,values_only=True)] for ws in book};book.close();self.sheet=QComboBox();self.sheet.addItems(list(self.samples));self.header=spin(1,20,1);form.addRow('학생 자료 시트',self.sheet);form.addRow('제목 행',self.header);self.columns={}
        labels={'id':'학생ID (없으면 진급 학번)','name':'이름','previous_id':'진급 전 학번','promoted_id':'진급 학번','grade':'진급 학년','home':'진급 본반','number':'진급 번호','choices':'선택과목(쉼표)'}
        for key,label in labels.items():self.columns[key]=QComboBox();form.addRow(label,self.columns[key])
        self.derive=QCheckBox('진급 학번에서 학년·반·번호 읽기 (4자리: 학년1+반1+번호2, 5자리: 학년1+반2+번호2)');v.addWidget(self.derive);v.addWidget(ui_note('학번 규칙이 학교 자료와 일치할 때만 체크하세요. 선택과목 이름만 있는 자료에는 진급 명단이 추가로 필요합니다.'));self.sheet.currentTextChanged.connect(self.refresh);self.header.valueChanged.connect(self.refresh);self.refresh();buttons=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);buttons.accepted.connect(self.accept);buttons.rejected.connect(self.reject);buttons.button(QDialogButtonBox.Cancel).setText('취소');v.addWidget(buttons);self.resize(670,530)
    def refresh(self,*args):
        rows=self.samples[self.sheet.currentText()];heads=rows[self.header.value()-1] if len(rows)>=self.header.value() else []
        aliases={'id':['학생ID','id'],'name':['이름','성명','학생명'],'previous_id':['진급 전 학번','진급전학번','이전학번'],'promoted_id':['진급 학번','진급학번','학번'],'grade':['학년'],'home':['반','본반'],'number':['번호'],'choices':['선택과목(쉼표)','선택과목','선택 과목']}
        for key,box in self.columns.items():
            box.clear();box.addItem('연결 안 함',None)
            for i,h in enumerate(heads):box.addItem(str(h or f'{i+1}열'),i)
            found=next((i for i,h in enumerate(heads) if str(h or '').strip() in aliases[key]),None)
            if found is not None:box.setCurrentIndex(found+1)
    def mapping(self):return dict(sheet=self.sheet.currentText(),header=self.header.value(),from_id=self.derive.isChecked(),**{k:b.currentData() for k,b in self.columns.items()})


def resolve_student_subject_names(owner,students,term):
    sem=str(term['settings']['semester']);unknown=sorted({(st['grade'],name) for st in students for name in st.get('selections',{}).get(sem,[]) if not any(c['grade']==st['grade'] and c['name']==name for c in term['courses'])})
    if not unknown:return students
    d=QDialog(owner);d.setWindowTitle('학생 파일의 과목명 연결');v=QVBoxLayout(d);v.addWidget(ui_note('학생 파일의 과목 이름을 현재 개설 과목과 연결합니다. 학교 시간표의 과목은 바뀌지 않습니다.'));grid=QTableWidget(len(unknown),3);grid.setHorizontalHeaderLabels(['학년','학생 파일의 이름','현재 과목']);v.addWidget(grid)
    for row,(g,name) in enumerate(unknown):
        grid.setItem(row,0,item(g,False));grid.setItem(row,1,item(name,False));box=QComboBox();box.addItem('과목 선택');box.addItems(sorted({c['name'] for c in term['courses'] if c['grade']==g}));grid.setCellWidget(row,2,box)
    buttons=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);buttons.accepted.connect(d.accept);buttons.rejected.connect(d.reject);buttons.button(QDialogButtonBox.Cancel).setText('취소');v.addWidget(buttons);d.resize(820,430)
    if not d.exec():raise ValueError('학생 과목명 연결을 취소했습니다. 기존 자료는 유지했습니다.')
    aliases={}
    for row,key in enumerate(unknown):
        box=grid.cellWidget(row,2)
        if box.currentIndex()==0:raise ValueError('모든 과목의 연결을 선택하세요.')
        aliases[key]=box.currentText()
    result=copy.deepcopy(students)
    for st in result:st['selections'][sem]=[aliases.get((st['grade'],name),name) for name in st['selections'].get(sem,[])]
    return result


class StudentLinkDialog(QDialog):
    def __init__(self,owner):
        super().__init__(owner);self.owner=owner;self.proposed=None;self.setWindowTitle('완성 시간표에 학생 자료 연결');v=QVBoxLayout(self);v.addWidget(ui_note('교사·과목·수업 시각·교실은 그대로 유지합니다. 최종 분반 배정이 있으면 우선 연결하고, 없는 배정은 현재 시간표 안에서 찾습니다.'));v.addWidget(ui_row(btn('학생 입력 양식 저장',self.template),btn('학생 파일 불러오기',self.load),None));self.note=ui_note('지원: .moveplan / .mban / JSON, 학생 명단·수강 배정 엑셀. 기존 학생은 가져온 학년만 교체합니다.');v.addWidget(self.note);self.grid=QTableWidget();v.addWidget(self.grid,1);self.buttons=QDialogButtonBox(QDialogButtonBox.Apply|QDialogButtonBox.Cancel);self.buttons.button(QDialogButtonBox.Apply).setText('검증한 학생 연결 적용');self.buttons.button(QDialogButtonBox.Apply).setEnabled(False);self.buttons.button(QDialogButtonBox.Apply).clicked.connect(self.accept);self.buttons.rejected.connect(self.reject);self.buttons.button(QDialogButtonBox.Cancel).setText('취소');v.addWidget(self.buttons);self.resize(1000,640)
    def template(self):
        p,_=QFileDialog.getSaveFileName(self,'학생 연결 양식','학생연결_입력양식.xlsx','Excel (*.xlsx)')
        if p:self.owner.guarded(lambda:student_link_template(self.owner.term,p))
    def load(self):
        p,_=QFileDialog.getOpenFileName(self,'학생 자료','','학생 자료 (*.xlsx *.moveplan *.mban *.json)')
        if not p:return
        def read():
            mapping=None
            if Path(p).suffix.lower()=='.xlsx':
                b=load_workbook(p,read_only=True);standard='학생명단' in b;b.close()
                if not standard:
                    d=StudentColumnsDialog(self.owner,p)
                    if not d.exec():return
                    mapping=d.mapping()
            students=resolve_student_subject_names(self.owner,read_student_link_file(p,self.owner.term,mapping),self.owner.term);self.proposed,audit,info=student_link_plan(self.owner.term,students,self.owner.legacy.table,self.owner.legacy.result_path)
            self.grid.clear();self.grid.setColumnCount(9);self.grid.setHorizontalHeaderLabels(['학번','이름','본반','선택 수','예정','실제','중복','문제','판정']);self.grid.setRowCount(len(audit['rows']))
            for r,row in enumerate(audit['rows']):
                for c,val in enumerate(row):self.grid.setItem(r,c,item(val,False))
            self.grid.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch);self.note.setText(f'학생 {info["students"]}명 · 개인 수업 검증 오류 {len(audit["issues"])}건 · 정원 미확인 {info["unknown_capacity"]}분반 · 학교 시간표 유지');self.buttons.button(QDialogButtonBox.Apply).setEnabled(True)
        self.proposed=None;self.buttons.button(QDialogButtonBox.Apply).setEnabled(False);self.owner.guarded(read)


class MovementPreparationWorker(QThread):
    completed=Signal(object)
    failed=Signal(str)
    def __init__(self,term,table,subjects,source,history,seconds):
        super().__init__();self.term=term;self.table=table;self.subjects=subjects;self.source=source;self.history=history;self.seconds=seconds;self.cancel_event=threading.Event()
    def cancel(self):self.cancel_event.set()
    def run(self):
        try:
            with ENGINE_LOCK:
                t,a,b=self.term,self.table,self.subjects
                structure=choice_structure_audit(t,self.source,require_rules=not t.get('native_moves_preserved',False))
                if structure['issues']:raise ValueError('선택과목 수업표 검증\n'+'\n'.join(structure['issues'][:16]))
                t['choice_rules']=structure['rules'];capture_move_locks(a);context=movement_seed_context(t,a,b)
                dirty=t.get('moves_dirty') or t.get('assignment_needs_seed') or t.get('seed_context')!=context
                if dirty and (not t.get('native_moves_preserved') or bool(partial_movement_locks(a)) or bool(read_json_sheet(a,PARTIAL_EDIT_SHEET,{}).get('released'))):
                    if not t.get('native_moves_preserved'):compile_moves(t,a,b)
                    seed_movements(t,a,b,self.seconds,cancel_event=self.cancel_event);t['moves_dirty']=False;t.pop('assignment_needs_seed',None)
                if self.cancel_event.is_set():raise ValueError('준비를 중단했습니다. 입력과 이전 배치는 유지했습니다.')
                write_json_sheet(a,'반별학점계획',make_class_credit_plan(t,self.source));write_json_sheet(a,'학생개별검증계획',{k:copy.deepcopy(t.get(k,{} if k in ('settings','grade_periods','extras') else [])) for k in ('settings','grade_periods','roster','courses','waves','students','detached_fixed','extras')});write_json_sheet(a,'연간참고',self.history)
                credit=class_credit_audit(a,b);student=student_timetable_audit(t,None,a,b)
                errors=[i['detail'] for i in credit['issues']+student['issues']]
                if errors:raise ValueError('\n'.join(errors[:16]))
                t['seed_context']=movement_seed_context(t,a,b);encode_books(t,a,b)
            self.completed.emit((t,a,b))
        except Exception as e:self.failed.emit(str(e))


GUIDED_STEPS = ['1. 자료 불러오기', '2. 학교·교사', '3. 학교 지정 과목',
                '4. 선택과목 수업표', '5. 점검·자동 편성', '6. 시간표 수정', '7. 결과·내보내기']
GUIDED_HINTS = [
    '시수 계산기 파일로 시작하거나, 저장한 시간표 작업을 이어서 엽니다.',
    '교사 이름과 학급 수·수업시간을 확인하세요. 이름을 바꾸면 담당 수업에도 반영됩니다.',
    '학년·과목을 골라 본반 수업의 담당 교사와 시수를 입력하세요.',
    '표를 직접 입력하거나 받은 표를 사용합니다. 같은 행은 동시 수업이며, 빈 교실과 본반의 참여 여부는 다릅니다.',
    '입력을 점검한 뒤 시간표를 만드세요. 이동수업을 먼저 배치하고 일반수업을 채웁니다.',
    '바꿀 수업 칸을 비우고 다시 편성하세요. 남겨 둔 수업은 현재 위치를 유지합니다.',
    '반·교사·이동수업 시간표와 검증 결과를 확인한 뒤 저장하세요.'
]


def ui_note(text):
    label = QLabel(text)
    label.setWordWrap(True)
    label.setProperty('role', 'hint')
    label.setMinimumWidth(0)
    return label


def ui_row(*widgets):
    container = QWidget()
    row = QHBoxLayout(container)
    row.setContentsMargins(0, 0, 0, 0)
    row.setSpacing(8)
    for widget in widgets:
        if widget is None:
            row.addStretch(1)
        else:
            row.addWidget(widget)
    return container


class GuidedWindow(FixedHomeWindow):
    def __init__(self, test_mode=False):
        self._guided_ready = False
        self._school_pending = False
        self._student_audit = None
        self._move_seen = False
        super().__init__(test_mode=test_mode)
        self._ui_park = QWidget(self)
        self._ui_park.hide()
        self._guided_shell()
        self._guided_start()
        self._guided_school()
        self._guided_normal()
        self._guided_moving()
        self._guided_solver()
        self._guided_edit()
        self._guided_results()
        self._legacy_start = self.legacy.start
        self.legacy.start = self.guided_legacy_start
        self._legacy_read_process=self.legacy.read_process;self.legacy.read_process=self.guided_read_process
        self.legacy.clock.timeout.disconnect();self.legacy.clock.timeout.connect(self.update_solver_runtime)
        self._workflow_started=None;self._workflow_ended=None;self._finish_requested=False;self._has_feasible=False
        self._guided_ready = True
        self._guided_style()
        self._prep_worker=None
        for key,fn in [('Ctrl+Z',self.legacy.undo.undo),('Ctrl+Y',self.legacy.undo.redo)]:
            action=next((a for a in self.legacy.findChildren(QAction) if a.shortcut().toString()==key),None)
            if action:self.addAction(action)
        self.school_tabs.setCurrentIndex(0)
        self.navigate(max(0, self.nav.currentRow()))
        self.status.setText('작업 내용을 한 파일에 저장하면 1·2학기를 함께 보관합니다.')
        self.ui_timer = QTimer(self)
        self.ui_timer.timeout.connect(self._guided_state)
        self.ui_timer.start(500)
        self._guided_state()

    def _guided_shell(self):
        old = self.takeCentralWidget()
        old.setParent(self._ui_park)
        old.hide()
        root = QWidget()
        root.setObjectName('guidedRoot')
        main = QVBoxLayout(root)
        main.setContentsMargins(14, 12, 14, 10)
        main.setSpacing(12)
        self.setCentralWidget(root)
        self.heading.setWordWrap(False)
        self.heading.setMinimumWidth(250)
        self.heading.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        self.term_box.setMinimumWidth(95)
        options = self._menu('설정', [('글자 크게 / 작게', self.font_dialog),
                                     ('제작자·오픈소스', lambda: self.legacy.show_licenses().exec())])
        main.addWidget(ui_row(self.heading, QLabel('편성 학기'), self.term_box,
                              btn('작업 열기', self.open), btn('저장', self.save), options))
        body = QHBoxLayout()
        body.setSpacing(16)
        self.nav.setFixedWidth(170)
        self.nav.setObjectName('stepNavigation')
        self.nav.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        for i, text in enumerate(GUIDED_STEPS):
            self.nav.item(i).setText(text)
            self.nav.item(i).setSizeHint(QSize(145, 52))
        body.addWidget(self.nav)
        body.addWidget(self.stack, 1)
        main.addLayout(body, 1)
        while self.stack.count():
            widget = self.stack.widget(0)
            self.stack.removeWidget(widget)
            widget.setParent(self._ui_park)
            widget.hide()
        self.pages, self._wrapped_pages = [], []
        for i, title in enumerate(GUIDED_STEPS):
            page = QWidget()
            page.setObjectName('stepPage')
            layout = QVBoxLayout(page)
            layout.setContentsMargins(0, 0, 0, 0)
            layout.setSpacing(10)
            label = QLabel(title)
            label.setProperty('role', 'pageTitle')
            layout.addWidget(label)
            layout.addWidget(ui_note(GUIDED_HINTS[i]))
            self.pages.append(layout)
            self._wrapped_pages.append(page)
            scroll = QScrollArea()
            scroll.setWidgetResizable(True)
            scroll.setFrameShape(QFrame.NoFrame)
            scroll.setWidget(page)
            self.stack.addWidget(scroll)
        footer = QFrame()
        footer.setObjectName('stepFooter')
        row = QHBoxLayout(footer)
        row.setContentsMargins(0, 10, 0, 0)
        self.previous_button = btn('← 이전', self.previous_step)
        self.step_position = QLabel()
        self.next_button = btn('다음 →', lambda: self.guarded(self.next_step))
        self.next_button.setProperty('primary', True)
        self.next_button.setMinimumWidth(190)
        row.addWidget(self.previous_button)
        row.addWidget(self.step_position)
        row.addStretch()
        row.addWidget(self.next_button)
        main.addWidget(footer)
        self.status.setWordWrap(False)
        self.status.setMinimumWidth(0)
        self.status.setMaximumHeight(22)
        self.status.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        self.status.setProperty('role', 'hint')
        main.addWidget(self.status)
        self.legacy.hide()
        self.legacy.setParent(self._ui_park)
        self.legacy_holders = {}

    def _menu(self, title, actions):
        button = QToolButton()
        button.setText(title)
        button.setPopupMode(QToolButton.InstantPopup)
        menu = QMenu(button)
        for text, callback in actions:
            if text is None:
                menu.addSeparator()
            else:
                action = menu.addAction(text)
                action.triggered.connect(lambda checked=False, fn=callback: self.guarded(fn))
        button.setMenu(menu)
        return button

    def _excel_menu(self, kinds):
        actions = []
        for kind in kinds:
            actions += [(EXCEL_LABELS[kind] + ' · 빈 양식 받기', lambda k=kind: self.save_excel_dialog(k)),
                        (EXCEL_LABELS[kind] + ' · 작성한 엑셀 불러오기', lambda k=kind: self.load_excel_dialog(k)), (None, None)]
        return self._menu('엑셀 입력', actions[:-1])

    def _group(self, title):
        group = QGroupBox(title)
        layout = QVBoxLayout(group)
        layout.setContentsMargins(12, 14, 12, 12)
        layout.setSpacing(10)
        return group, layout

    def _assignment_controls(self):
        auto = btn('전체 수업 교사 자동 배정', lambda: self.guarded(self.assign_teachers))
        auto.setToolTip('현재 학기의 학교 지정 과목과 선택과목 수업 전체를 함께 배정합니다. 화면의 필터와 관계없이 전체를 계산합니다.')
        keep = QCheckBox('기존 담당 유지')
        keep.setChecked(self._assignment_keep)
        keep.setToolTip('선택하면 담당 교사가 없는 수업만 채웁니다. 해제하면 수동 입력한 담당도 다시 배정합니다.')
        keep.toggled.connect(self.set_assignment_keep)
        self._assignment_checks.append(keep)
        return auto, keep

    def _undo_action(self):
        button = btn('자동 배정 되돌리기', self.undo_teacher_assignment)
        button.setEnabled(self._assignment_snapshot is not None)
        self._assignment_undo_buttons.append(button)
        return button

    def _guided_start(self):
        v = self.pages[0]
        self.current_work = ui_note('')
        self.current_work.setObjectName('currentWork')
        v.addWidget(self.current_work)
        choose = btn('시수 계산기 파일 선택', self.choose_sisu)
        choose.setProperty('primary', True)
        v.addWidget(ui_row(choose, btn('저장한 작업 이어하기', self.open), None,
                           self._menu('다른 입력 방법', [('기존 .mandu 가져오기', self.import_native)]),
                           self._excel_menu(['start'])))
        self.sisu_path.setPlaceholderText('시수 계산기 저장파일 (.sisu) · 파일 선택 또는 경로 입력 후 Enter')
        self.sisu_path.returnPressed.connect(lambda: self.guarded(self.read_sisu))
        v.addWidget(self.sisu_path)
        self.import_preview, layout = self._group('가져올 내용 확인')
        layout.addWidget(self.import_school)
        layout.addWidget(ui_row(QLabel('교사 정원 기준'), self.scenario))
        row = QHBoxLayout()
        for g, field in self.import_classes.items():
            field.setMaximumWidth(115)
            row.addWidget(QLabel(g + '학년 학급 수'))
            row.addWidget(field)
        layout.addLayout(row)
        self.import_counts.setMinimumHeight(100)
        self.import_counts.setEditTriggers(QAbstractItemView.NoEditTriggers)
        layout.addWidget(self.import_counts, 1)
        layout.addWidget(ui_note('학교 이름·조정 정원·개설 과목을 가져옵니다. 교사 이름은 국어1·국어2처럼 만든 뒤 다음 단계에서 바꿀 수 있습니다.'))
        v.addWidget(self.import_preview, 1)
        self.empty_start = ui_note('① 파일 선택  →  ② 학급 수 확인  →  ③ 아래의 다음 버튼\n\n저장한 .manduy 파일은 위의 「저장한 작업 이어하기」로 여세요. 두 학기 자료가 함께 열립니다.')
        v.addWidget(self.empty_start, 1)
        self.import_preview.hide()

    def _guided_school(self):
        v = self.pages[1]
        self.school_name.setMinimumWidth(150)
        self.year.setMaximumWidth(100)
        self.school_apply = btn('학교 설정 적용', lambda: self.guarded(self.commit_school))
        v.addWidget(ui_row(QLabel('학교'), self.school_name, QLabel('학년도'), self.year,
                          self.school_apply, None, self._excel_menu(['roster', 'school'])))
        old_tabs = self.school_tabs
        old_tabs.setParent(self._ui_park)
        self.school_tabs = QTabWidget()
        v.addWidget(self.school_tabs, 1)
        teachers = QWidget()
        tv = QVBoxLayout(teachers)
        tv.setContentsMargins(0, 10, 0, 0)
        self.school_tabs.addTab(teachers, '교사 명단')
        self.roster_department = QComboBox()
        self.roster_department.addItem('전체 교과', '')
        self.roster_search = QLineEdit()
        self.roster_search.setPlaceholderText('교사 이름 검색')
        self.roster_search.setMaximumWidth(220)
        self.roster_extra = QCheckBox('학기 연결·요일·비고 보기')
        tv.addWidget(ui_row(self.roster_department, self.roster_search, None,
                            btn('교사 추가', self.add_teacher_row),
                            self._menu('명단 관리', [('이름 일괄 붙여넣기', self.paste_names),
                                                   ('선택 교사 삭제', self.remove_teacher),
                                                   ('현재 명단을 다른 학기로 복사', self.copy_roster)])))
        grid = self.roster_grid
        grid.setMinimumHeight(120)
        grid.setHorizontalHeaderLabels(['교과', '교사 이름', '권장 시수', '육아시간', '육아 요일', '다른 학기 연결', '비고', '현재 시수', '일반 / 이동', '담당 과목'])
        header = grid.horizontalHeader()
        header.setStretchLastSection(False)
        for visual, logical in enumerate((0, 1, 7, 2, 9, 3, 4, 5, 6, 8)):
            header.moveSection(header.visualIndex(logical), visual)
        for col, width in ((0, 120), (1, 110), (7, 75), (2, 75), (3, 165), (9, 260)):
            grid.setColumnWidth(col, width)
        header.setSectionResizeMode(9, QHeaderView.Stretch)
        tv.addWidget(grid, 1)
        self.roster_count.setWordWrap(False)
        self.roster_count.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        tv.addWidget(ui_row(self.roster_count, self.roster_extra))
        tv.addWidget(ui_note('육아시간은 교사 행에서 선택합니다. 학기 연결은 같은 이름이면 자동으로 되며, 이름이 달라졌으면 「학기 연결」 칸에서 선택하세요.'))
        self.roster_extra.toggled.connect(lambda value: [grid.setColumnHidden(c, not value) for c in (4, 5, 6, 8)])
        for c in (4, 5, 6, 8):
            grid.setColumnHidden(c, True)
        self.roster_department.currentIndexChanged.connect(self.filter_roster)
        self.roster_search.textChanged.connect(self.filter_roster)
        school = QWidget()
        sv = QVBoxLayout(school)
        sv.setContentsMargins(0, 10, 0, 0)
        self.school_tabs.addTab(school, '학급·수업시간')
        classes = QGridLayout()
        classes.addWidget(QLabel('학년'), 0, 0)
        classes.addWidget(QLabel('학급 수'), 0, 1)
        classes.addWidget(QLabel('창체 시간 · 예: 월1, 수5, 수6'), 0, 2)
        for r, g in enumerate(('1', '2', '3'), 1):
            self.class_spins[g].setMaximumWidth(120)
            classes.addWidget(QLabel(g + '학년'), r, 0)
            classes.addWidget(self.class_spins[g], r, 1)
            classes.addWidget(self.activity_edits[g], r, 2)
        classes.setColumnStretch(2, 1)
        sv.addLayout(classes)
        sv.addWidget(QLabel('요일별 마지막 교시'))
        self.period_grid.setMinimumHeight(140)
        self.period_grid.setMaximumHeight(170)
        self.period_grid.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        sv.addWidget(self.period_grid)
        self.school_advanced = QCheckBox('점심·체육·육아 기준·학기 비교 설정')
        sv.addWidget(self.school_advanced)
        extra = QWidget()
        form = QFormLayout(extra)
        form.setContentsMargins(0, 0, 0, 0)
        for label, widget in [('점심 전 마지막 교시', self.lunch), ('체육 동시 수업 최대', self.pe),
                              ('육아시간 마지막 교시 기준', self.care_last), ('수업 없는 칸 이름', self.block_names),
                              ('1·2학기 부담 교대 강도', self.history_weight)]:
            form.addRow(label, widget)
        sv.addWidget(extra)
        extra.hide()
        self.school_advanced.toggled.connect(extra.setVisible)
        sv.addWidget(ui_row(self._menu('추가 편성 조건', [('회의·협의 시간', self.meeting_dialog),
                                                         ('교과·특별실·대강 규칙', self.rules_dialog),
                                                         ('벌점·상세 편성 기준', self.legacy.edit_criteria)]), None))
        sv.addStretch()
        for widget in [self.school_name, self.year, *self.class_spins.values(), *self.activity_edits.values(), self.lunch, self.pe, self.care_last, self.block_names, self.history_weight]:
            signal = widget.textChanged if isinstance(widget, QLineEdit) else widget.valueChanged if isinstance(widget, QSpinBox) else widget.currentIndexChanged
            signal.connect(self.school_pending)
        self.period_grid.itemChanged.connect(self.school_pending)
        self.refresh_roster_filter()

    def _guided_normal(self):
        v = self.pages[2]
        v.addWidget(ui_row(QLabel('학년'), self.normal_grade_filter, QLabel('교과'), self.normal_dept_filter,
                          QLabel('과목'), self.normal_subject_filter, None, self._excel_menu(['normal'])))
        auto, keep = self._assignment_controls()
        v.addWidget(ui_row(auto, keep, None, self._menu('과목 관리', [
            ('다른 교과 교사 추가 허용', lambda: self.add_extra_for_current(False)),
            ('과목 행 추가', self.add_normal), ('선택 행 삭제', self.delete_normal),
            ('분리한 고정반을 이동수업으로 되돌리기', self.restore_selected_fixed)])))
        grid = self.normal_grid
        grid.setMinimumHeight(120)
        grid.setHorizontalHeaderLabels(['학년', '반', '과목', '교과', '학점', '담당 교사', '시수', '교사2', '시수2', '교사3', '시수3', '교사4', '시수4'])
        for c, width in enumerate((48, 48, 200, 130, 58, 125, 58, 125, 58, 125, 58, 125, 58)):
            grid.setColumnWidth(c, width)
        grid.horizontalHeader().setStretchLastSection(False)
        self.normal_more.setText('여러 교사로 시수 나누기')
        self.normal_more.toggled.disconnect()
        self.normal_more.toggled.connect(self.toggle_normal_columns)
        self.normal_more.setChecked(any(grid.item(r, 7) and grid.item(r, 7).text() for r in range(grid.rowCount())))
        self.toggle_normal_columns(self.normal_more.isChecked())
        v.addWidget(grid, 1)
        self.normal_filter_count.setWordWrap(False)
        v.addWidget(ui_row(self.normal_filter_count, self.normal_more, None, self._undo_action()))
        v.addWidget(ui_note('교사 칸을 눌러 해당 교과 교사를 선택하거나 이름을 입력하세요. 「분배 필요」 과목에는 전체 교사가 표시됩니다.'))

    def toggle_normal_columns(self, on):
        for c in range(7, 13):
            self.normal_grid.setColumnHidden(c, not on)
        self.normal_grid.horizontalHeader().setSectionResizeMode(2, QHeaderView.Interactive if on else QHeaderView.Stretch)
        if on:
            self.normal_grid.setColumnWidth(2, 200)

    def _guided_moving(self):
        v = self.pages[3]
        v.addWidget(ui_row(btn('수업표 직접 편집', lambda:self.guarded(self.edit_movement_table)), btn('이동수업 파일 가져오기', self.import_moves),
                          btn('분반 수로 초안 만들기', lambda: self.guarded(self.simple_dialog)), None,
                          self._excel_menu(['moving', 'simple', 'choices']),
                          self._menu('수업표 관리', [('선택 분반을 본반 수업으로 분리', self.edit_wave),
                                                    ('선택한 두 분반 맞교환', self.swap_sections),
                                                    ('다른 교과 교사 추가 허용', lambda: self.add_extra_for_current(True)),
                                                    ('과목·교과 연결', self.map_move_course),
                                                    ('학생 선택 엑셀 연결(참고용)', self.import_choices),
                                                    ('교사 동시 담당 확인', self.check_move_teachers),('본반별 차수·학점 확인',self.show_choice_audit)])))
        v.addWidget(ui_row(QLabel('학년'), self.move_grade_filter, QLabel('차수'), self.move_wave_filter,
                          QLabel('과목'), self.move_subject_filter, None))
        self.move_summary.setProperty('role', 'hint')
        v.addWidget(self.move_summary)
        self.move_tabs.setTabText(0, '차수별 수업표')
        self.move_tabs.setTabText(1, '과목별 분반 수')
        self.move_tabs.setMinimumHeight(150)
        v.addWidget(self.move_tabs, 1)
        auto, keep = self._assignment_controls()
        v.addWidget(ui_row(btn('선택 칸 교사 배정', lambda: self.guarded(self.allocate_selected_section)), auto, keep, None, self._undo_action()))
        self.student_connection = ui_note('')
        v.addWidget(self.student_connection)

    def apply_move_filter(self, *args):
        result = super().apply_move_filter(*args)
        if getattr(self, '_guided_ready', False):
            for row, wave in enumerate(effective_moving_waves(getattr(self, 'visible_waves', []))):
                header = self.wave_matrix.verticalHeaderItem(row)
                if header:
                    old = header.text()
                    title = re.sub(r'^\d+학년\s*', '', str(wave['label']))
                    title = re.sub(r'\s*·\s*\d+학점$', '', title)
                    header.setText(f'{wave["grade"]}학년 · {title}\n{wave["hours"]}학점 · 참여 {compact_homes(wave["participants"])}')
                    header.setToolTip(old + '\n같은 행은 한 차수로 함께 이동합니다.')
        return result

    def _replace_legacy_page(self, index):
        old = self.legacy.stack.widget(index)
        self.legacy.stack.removeWidget(old)
        old.setParent(self._ui_park)
        old.hide()
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        self.legacy.stack.insertWidget(index, page)
        self.legacy.pages[index] = layout
        return layout

    def _guided_solver(self):
        v = self.pages[4]
        self.solve_tabs = QTabBar()
        self.solve_tabs.addTab('① 입력 점검')
        self.solve_tabs.addTab('② 자동 편성')
        self.legacy.preset.setCurrentIndex(1)
        self.solve_tabs.setExpanding(False)
        self.solve_tabs.currentChanged.connect(self.solver_mode.setCurrentIndex)
        self.solver_mode.currentIndexChanged.connect(self.solve_tabs.setCurrentIndex)
        self.stop_button = btn('준비·편성 중단', self.cancel_preparation)
        v.addWidget(ui_row(self.solve_tabs, None, btn('입력 점검', lambda: self.guarded(self.preflight)),
                          self.stop_button, self._excel_menu(['conditions']),
                          self._menu('점검 도구', [('점검 결과 엑셀 저장', self.legacy.export_report),
                                                 ('AI 검토 안내 저장', self.export_ai_guide)])))
        holder = QVBoxLayout()
        v.addLayout(holder, 1)
        self.legacy_holders[4] = holder
        check = self._replace_legacy_page(5)
        check.addWidget(self.legacy.summary_label)
        self.legacy.summary_label.setMinimumHeight(48)
        check.addWidget(ui_row(self.legacy.level_filter, self.legacy.search))
        split = QSplitter(Qt.Vertical)
        split.addWidget(self.legacy.issue_tree)
        detail = QWidget()
        dv = QVBoxLayout(detail)
        dv.setContentsMargins(0, 0, 0, 0)
        dv.addWidget(self.issue_detail)
        dv.addWidget(ui_row(self.issue_location, self.issue_jump_button))
        split.addWidget(detail)
        split.setStretchFactor(0, 3)
        split.setStretchFactor(1, 1)
        split.setSizes([300, 120])
        check.addWidget(split, 1)
        check.addWidget(self.legacy.core_box)
        self.legacy.core_box.setMaximumHeight(80)
        self.legacy.core_box.setVisible(bool(self.legacy.core_box.toPlainText()))
        run = self._replace_legacy_page(6)
        for i, text in enumerate(('빠른 확인', '표준', '정밀', '시간 직접 설정')):
            self.legacy.preset.setItemText(i, text)
        run.addWidget(ui_row(QLabel('탐색 강도'), self.legacy.preset, None))
        self.time_summary=ui_note('');run.addWidget(self.time_summary)
        self.time_explanation=ui_note('탐색 설정 합계는 전체 완료 제한시간이 아닙니다. 준비·이동 배치·첫 해·일반 최적화를 비교안마다 계산하며 모델 생성·검증·파일 저장 시간은 별도입니다.');run.addWidget(self.time_explanation)
        run.addWidget(ui_row(QLabel('결과 폴더'), self.legacy.out_folder, btn('폴더 선택', self.legacy.choose_output)))
        self.run_settings = QCheckBox('세부 탐색 설정')
        run.addWidget(self.run_settings)
        advanced = QWidget()
        av = QVBoxLayout(advanced)
        av.setContentsMargins(0, 0, 0, 0)
        av.addWidget(ui_row(QLabel('완성 결과 비교 횟수'), self.staged_rounds,
                            QLabel('이동수업 탐색(1안)'), self.staged_seconds, None))
        av.addWidget(self.legacy.advanced)
        repeat=self.legacy.run_fields.get('full_repeat')
        if repeat:
            label=self.legacy.advanced.layout().labelForField(repeat)
            if label:label.hide()
            repeat.hide()
        av.addWidget(ui_note('교사와 분반은 유지합니다. 여러 비교안은 완성한 시간표의 개선용이며, 실패한 편성을 자동 복구하는 기능이 아닙니다.'))
        advanced.hide()
        self.run_settings.toggled.connect(advanced.setVisible)
        self.legacy.preset.currentIndexChanged.connect(lambda n: self.run_settings.setChecked(True) if n == 3 else None)
        run.addWidget(advanced)
        self.finish_button=btn('중단하고 현재 최선 결과 저장',lambda:self.guarded(self.finish_current_result))
        self.finish_button.setStyleSheet('font-weight:bold;padding:7px 12px;background:#e7f3e8;border:1px solid #91b895;')
        run.addWidget(ui_row(self.finish_button,None))
        self.solution_state=ui_note('아직 실행하지 않았습니다.');run.addWidget(self.solution_state)
        run.addWidget(self.legacy.phase)
        run.addWidget(self.legacy.elapsed)
        run.addWidget(self.legacy.progress)
        self.legacy.plot.setMinimumHeight(100)
        self.legacy.plot.setMaximumHeight(180)
        run.addWidget(self.legacy.plot, 1)
        logs = QCheckBox('실행 기록 보기')
        run.addWidget(logs)
        run.addWidget(self.legacy.log, 1)
        self.legacy.log.hide()
        logs.toggled.connect(self.legacy.log.setVisible)
        for control in (self.legacy.preset,self.staged_rounds,self.staged_seconds,*self.legacy.run_fields.values()):
            (control.currentIndexChanged if isinstance(control,QComboBox) else control.valueChanged).connect(self.update_solver_runtime)

    def _guided_edit(self):
        v = self.pages[5]
        v.addWidget(ui_row(btn('선택 칸 비우기', lambda: self.guarded(self.clear_cells)),
                          btn('선택 반 수업 비우기', lambda: self.guarded(self.clear_class_rows)),
                          btn('교사 배치 금지', self.legacy.ban_from_selection), None,
                          self._excel_menu(['fixed', 'conditions']),
                          self._menu('수정 도구', [('선택 칸에 과목 고정', self.legacy.fix_subject_here),
                                                ('이동수업 시간 잠금 / 해제', self.legacy.toggle_move_lock),
                                                ('창체 칠하기', lambda: self.legacy.set_brush('창체')),
                                                ('수업 없음 칠하기', lambda: self.legacy.set_brush('수업없음')),
                                                ('선택 도구로 돌아가기', lambda: self.legacy.set_brush(None)),
                                                ('이동수업 코드 도구 표시', lambda: self.legacy.palette_tabs.setVisible(not self.legacy.palette_tabs.isVisible())),
                                                ('정보·금지 규칙 패널', self.legacy.toggle_side),
                                                ('화면 맞춤', self.legacy.fit_fixed)])))
        v.addWidget(ui_row(QLabel('교사별 강조'), self.legacy.teacher_focus, self.legacy.brush_label, None,
                          self.legacy.apply_all))
        holder = QVBoxLayout()
        v.addLayout(holder, 1)
        self.legacy_holders[5] = holder
        layout = self.legacy.pages[4]
        for i in range(layout.count()):
            widget = layout.itemAt(i).widget()
            if widget and widget is not self.legacy.palette_tabs and not isinstance(widget, QSplitter):
                widget.hide()
        self.legacy.palette_tabs.hide()
        self.legacy.side_tabs.hide()
        self.legacy.apply_all.setText('이동 차수의 참여 반 함께 수정')
        self.legacy.apply_all.setChecked(True)

    def _guided_results(self):
        v = self.pages[6]
        self.result_files = QComboBox()
        self.result_files.setMinimumWidth(180)
        self.result_files.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.result_files.currentIndexChanged.connect(self.select_result_file)
        self.personal_button = btn('학생 개인 시간표 저장', lambda: self.guarded(self.personal))
        self.student_link_button=btn('학생 자료 연결',lambda:self.guarded(self.link_students))
        v.addWidget(ui_row(self.result_files, btn('결과 엑셀 저장', self.export_result_copy), 
                          self._menu('내보내기·분석', [('다른 결과 엑셀 열기', self.legacy.open_result),
                                                     ('현재 학기 .mandu 저장', self.export_native),
                                                     ('교사별 벌점 상세', self.legacy.penalty_table),
                                                     ('공유용 사본 저장', self.legacy.share_result),
                                                     ('개인 시간표 한 장당 인원', self.personal_options)])))
        self.result_validation = ui_note('')
        self.result_validation.setObjectName('validationStatus')
        v.addWidget(self.result_validation)
        v.addWidget(ui_row(self.student_link_button,self.personal_button,ui_note('학교 시간표 완성 후에도 학생 자료를 연결할 수 있습니다.'),None))
        holder = QVBoxLayout()
        v.addLayout(holder, 1)
        self.legacy_holders[6] = holder
        result = self._replace_legacy_page(7)
        self._legacy_result_targets = self.legacy.result_targets
        self._legacy_result_preview = self.legacy.preview_result
        self._legacy_show_result = self.legacy.show_result
        self.legacy.result_type.currentTextChanged.disconnect()
        self.legacy.result_target.currentIndexChanged.disconnect()
        self.legacy.result_type.addItems(['학생', '학생검증'])
        self.legacy.result_targets = self.guided_result_targets
        self.legacy.preview_result = self.guided_result_preview
        self.legacy.show_result = self.guided_show_result
        self.legacy.result_type.currentTextChanged.connect(self.guided_result_targets)
        self.legacy.result_target.currentIndexChanged.connect(self.guided_result_preview)
        self.legacy.result_type.setMinimumWidth(130)
        self.legacy.result_target.setMinimumWidth(190)
        result.addWidget(ui_row(QLabel('보기'), self.legacy.result_type, self.legacy.result_target, None,
                                btn('이 결과 수정하기', lambda: self.guarded(self.edit_selected_result))))
        self.legacy.result_grid.setMinimumHeight(150)
        result.addWidget(self.legacy.result_grid, 1)
        self.student_issue_detail = QTextBrowser()
        self.student_issue_detail.setMaximumHeight(110)
        self.student_issue_detail.setMinimumHeight(80)
        self.student_issue_detail.hide()
        result.addWidget(self.student_issue_detail)
        self.legacy.result_grid.currentCellChanged.connect(self.show_student_issue_detail)
        result.addWidget(self.legacy.fairness)
        self.legacy.fairness.setProperty('role', 'hint')
        self._sync_result_files()

    def _guided_style(self):
        self.setStyleSheet('''
        QWidget#guidedRoot { background:#f6f8fb; color:#243747; }
        QWidget#stepPage { background:#f6f8fb; }
        QLabel[role="pageTitle"] { font-size:21px; font-weight:600; color:#18384f; padding:0 0 3px; }
        QLabel[role="hint"] { color:#5c6d7c; padding:2px 0; }
        QLabel#currentWork,QLabel#validationStatus { background:#e9f2f6; border-radius:6px; padding:10px; }
        QListWidget#stepNavigation { border:0; background:#eaf0f5; border-radius:7px; outline:0; }
        QListWidget#stepNavigation::item { border:0; margin:3px; padding:8px 7px; border-radius:5px; color:#536978; }
        QListWidget#stepNavigation::item:selected { background:#245e81; color:white; font-weight:bold; }
        QGroupBox { border:1px solid #d5dfe7; border-radius:7px; margin-top:10px; padding-top:6px; }
        QGroupBox::title { subcontrol-origin:margin; left:12px; padding:0 5px; font-weight:bold; }
        QPushButton,QToolButton { min-height:27px; padding:4px 9px; border:1px solid #c9d5df; border-radius:5px; background:white; }
        QPushButton:hover,QToolButton:hover { background:#edf4f9; border-color:#7598af; }
        QPushButton[primary="true"] { color:white; background:#245e81; border-color:#245e81; font-weight:bold; }
        QPushButton[primary="true"]:disabled { background:#b2c1cc; border-color:#b2c1cc; }
        QLineEdit,QSpinBox,QComboBox { min-height:28px; padding:2px 6px; background:white; border:1px solid #c9d5df; border-radius:4px; }
        QTableView,QTreeView { background:white; alternate-background-color:#f5f8fb; gridline-color:#dce4eb; selection-background-color:#dcecf7; selection-color:#18384f; }
        QHeaderView::section { background:#edf2f6; color:#38546a; padding:6px 4px; border:0; border-right:1px solid #d6e0e7; border-bottom:1px solid #d6e0e7; }
        QTabWidget::pane { border:0; }
        QTabBar::tab { padding:8px 14px; border:0; color:#607583; }
        QTabBar::tab:selected { color:#204f6d; background:white; border-bottom:3px solid #2d779a; }
        QFrame#stepFooter { border-top:1px solid #d9e1e8; }
        ''')
        self.normal_grid.verticalHeader().setDefaultSectionSize(40)
        self.empty_start.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        self.normal_grid.setAlternatingRowColors(True)
        self.roster_grid.setAlternatingRowColors(True)
        self.update_roster_allocation()

    def school_pending(self, *args):
        if self._guided_ready and not self.loading:
            self._school_pending = True
            self.mark()
            self.school_apply.setText('학교 설정 적용 ●')

    def commit_school(self):
        old=copy.deepcopy(self.annual);a,b,settings=self.legacy.table,self.legacy.subjects,self.legacy.settings
        try:self.setFocus(Qt.OtherFocusReason);self.apply_school();self.apply_identity()
        except Exception:
            self.annual=old;self.legacy.table,self.legacy.subjects,self.legacy.settings=a,b,settings;raise
        self._school_pending=False;self.school_apply.setText('학교 설정 적용');self.status.setText('학교 이름·학급 수·수업시간 설정을 적용했습니다.')

    def stash(self):
        if getattr(self, '_guided_ready', False) and self._school_pending and not self.loading:
            self.commit_school()
        return super().stash()

    def restore_active(self):
        busy = getattr(self, '_guided_ready', False)
        self._guided_ready = False
        if hasattr(self, 'legacy'):
            self.legacy.__dict__.pop('result_path', None)
            previous_book = self.legacy.__dict__.pop('result_wb', None)
            if previous_book is not None:
                previous_book.close()
            if hasattr(self.legacy, 'result_grid'):
                self.legacy.result_grid.clearContents()
                self.legacy.result_grid.setRowCount(0)
        try:
            result = super().restore_active()
        finally:
            self._guided_ready = busy
        self._school_pending = False
        self._student_audit = None
        self._move_seen = False
        if busy:
            if not getattr(self.legacy, 'result_path', None):
                self.legacy.result_target.clear()
            self.school_apply.setText('학교 설정 적용')
            self.refresh_roster_filter()
            self._sync_result_files()
            self.navigate(max(0, self.nav.currentRow()))
        return result

    def fill_roster(self):
        result = super().fill_roster()
        if self._guided_ready:
            self.refresh_roster_filter()
        return result

    def refresh_roster_filter(self):
        if not hasattr(self, 'roster_department'):
            return
        self._combo_values(self.roster_department, [t['bucket'] for t in self.term['roster']], '전체 교과')
        self.filter_roster()

    def filter_roster(self, *args):
        dep = self.roster_department.currentData()
        text = self.roster_search.text().strip()
        for row, teacher in enumerate(self.term['roster']):
            self.roster_grid.setRowHidden(row, bool(dep and dep != teacher['bucket']) or bool(text and text not in teacher['name']))

    def update_roster_allocation(self):
        super().update_roster_allocation()
        if not getattr(self, '_guided_ready', False):
            return
        grid = self.roster_grid
        blocked = grid.blockSignals(True)
        for row in range(grid.rowCount()):
            cell = grid.item(row, 9)
            lines = (cell.toolTip() or cell.text()).splitlines() if cell else []
            if cell and len(lines) > 3:
                cell.setText('\n'.join(lines[:2]) + f'\n외 {len(lines)-2}과목 · 마우스를 올려 전체 보기')
            grid.setRowHeight(row, max(42, min(76, len(lines)*17+16)))
        grid.blockSignals(blocked)

    def fill_normal(self):
        result = super().fill_normal()
        if self._guided_ready and any(self.normal_grid.item(r, c) and self.normal_grid.item(r, c).text() for r in range(self.normal_grid.rowCount()) for c in (7, 9, 11)):
            self.normal_more.setChecked(True)
        return result

    def navigate(self, index):
        if not self._guided_ready:
            return super().navigate(index)
        result = super().navigate(index)
        if index == 3 and not self._move_seen:
            self._move_seen = True
            if self.move_grade_filter.currentData() == 0 and self.term['waves']:
                self.move_grade_filter.setCurrentIndex(self.move_grade_filter.findData(min(w['grade'] for w in self.term['waves'])))
        if index==5 and self.legacy.fixed and not self.legacy.fitted:
            self.legacy.compact=False;self.legacy.fixed.setWordWrap(True)
            for c in range(self.legacy.fixed.model().columnCount()):self.legacy.fixed.setColumnWidth(c,90)
            for r in range(self.legacy.fixed.model().rowCount()):self.legacy.fixed.setRowHeight(r,50)
        if index == 6:
            self._sync_result_files()
            self._refresh_student_audit()
        self.status.clear()
        self._guided_state()
        return result

    def show_legacy(self, mode, page):
        if not self._guided_ready:
            return super().show_legacy(mode, page)
        self.reparenting = True
        try:
            self.legacy.stack.setParent(self._wrapped_pages[page])
            self.legacy_holders[page].addWidget(self.legacy.stack)
            self.legacy.nav.setCurrentRow(mode)
            self.legacy.stack.setCurrentIndex(mode)
            self.legacy.stack.show()
            if hasattr(self, 'solve_tabs'):
                self.solve_tabs.blockSignals(True)
                self.solve_tabs.setCurrentIndex(self.solver_mode.currentIndex())
                self.solve_tabs.blockSignals(False)
        finally:
            self.reparenting = False

    def update_heading(self):
        if not self._guided_ready:
            return super().update_heading()
        self.heading.setText(f'{self.annual.get("school") or "만두 시간표만들기 4.0"}  ·  {self.annual["year"]}학년도')

    def previous_step(self):
        self.nav.setCurrentRow(max(0, self.nav.currentRow()-1))

    def next_step(self):
        step = self.nav.currentRow()
        self.setFocus(Qt.OtherFocusReason)
        if step == 0:
            if self.preview_data is not None:
                return self.apply_sisu()
            if not self.term['roster']:
                return self.choose_sisu()
        if step == 1 and self._school_pending:
            self.commit_school()
        if step == 4:
            return self.run_fresh()
        if step == 5:
            self.term['placement_mode'] = 'partial'
            return self.run()
        if step == 6:
            return self.save()
        self.nav.setCurrentRow(min(6, step+1))

    def _guided_state(self):
        if not self._guided_ready:
            return
        self.update_heading()
        self.heading.show()
        step = max(0, self.nav.currentRow())
        running = bool(self.legacy.process and self.legacy.process.state() != QProcess.NotRunning)
        pending = getattr(self.legacy, 'pending_run', None)
        busy = running or getattr(self, '_preparing', False) or bool(pending is not None and not pending[0])
        for index in (0, 1, 2, 3, 5):
            self.stack.widget(index).setEnabled(not busy)
        self.term_box.setEnabled(not busy)
        self.step_position.setText(f'{step+1} / 7 단계  ·  {self.semester}학기')
        self.previous_button.setEnabled(step > 0 and not busy)
        labels = ['확인하고 교사 입력 →', '학교 지정 과목 입력 →', '선택과목 수업표 →', '입력 점검으로 →', '전체 시간표 만들기', '빈 칸 다시 편성', '작업 저장']
        self.next_button.setText(labels[step] if not busy else '편성 준비 중…' if not running else '편성 중…')
        self.next_button.setEnabled(not busy)
        self.stop_button.setEnabled(running or getattr(self,'_preparing',False))
        preview = self.preview_data is not None
        self.import_preview.setVisible(preview)
        self.empty_start.setVisible(not preview)
        self.current_work.setVisible(bool(self.term['roster']))
        self.current_work.setText(f'현재 작업: {self.annual.get("school") or "학교 이름 미입력"} · {self.annual["year"]}학년도 · {self.semester}학기 교사 {len(self.term["roster"])}명\n다음 단계에서 현재 자료를 확인하거나 다른 파일을 선택해 새로 시작하세요.')
        if step == 0 and not preview and not self.term['roster']:
            self.next_button.setText('시수 계산기 파일 선택')
        count = sum(int(s.get('grade', 0)) in (2, 3) for s in self.term.get('students', []))
        self.student_connection.setText(f'학생 {count}명 연결 · 결과 편성 후 개인 시간표도 검증합니다.' if count else '학교 시간표 편성 가능 · 학생 자료는 완성 후 7단계에서 연결할 수 있습니다.')
        self.personal_button.setEnabled(bool(count and getattr(self.legacy, 'result_path', None)) and not busy)
        self.student_link_button.setEnabled(bool(getattr(self.legacy,'result_path',None)) and not busy)
        self.personal_button.setToolTip('검증 오류가 없는 학생 시간표를 학년별 엑셀로 저장합니다.' if count else '옆의 학생 자료 연결에서 진급 명단·선택·분반을 연결하세요.')
        self.status.setToolTip(self.status.text())
        self.school_apply.setEnabled(not running)
        self.legacy.preset.setEnabled(not busy)
        self.legacy.out_folder.setEnabled(not busy)
        self.run_settings.setEnabled(not busy)
        self.legacy.advanced.setEnabled(not busy);self.staged_rounds.setEnabled(not busy);self.staged_seconds.setEnabled(not busy)
        self.update_solver_runtime()

    def _set_editing_locked(self, locked):
        super()._set_editing_locked(locked)
        if self._guided_ready:
            self._guided_state()

    def read_sisu(self):
        result = super().read_sisu()
        if self._guided_ready:
            self._guided_state()
        return result

    def jump_diagnostic_issue(self, item, column=0):
        result = super().jump_diagnostic_issue(item, column)
        issue = item.data(0, Qt.UserRole) if item else None
        if self._guided_ready and issue and issue.get('sheet') == '교사목록':
            self.school_tabs.setCurrentIndex(0)
            self.roster_department.setCurrentIndex(0)
            self.roster_search.clear()
        return result

    def guided_legacy_start(self, *args, **kwargs):
        try:
            return self._legacy_start(*args, **kwargs)
        finally:
            if not (self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning) and getattr(self.legacy,'pending_run',None) is None and not getattr(self,'_preparing',False):self._workflow_ended=time.monotonic()
            self._guided_state()

    def guided_read_process(self):
        self._legacy_read_process()
        if '[저장가능]' in self.legacy.log.toPlainText():self._has_feasible=True
        self.update_solver_runtime()

    def update_solver_runtime(self,*args):
        if not getattr(self,'_guided_ready',False) or not hasattr(self,'time_summary'):return
        running=bool(self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning)
        preparing=getattr(self,'_preparing',False);cfg=staged_config(self.legacy.table);cfg.update(rounds=self.staged_rounds.value(),move_seconds=self.staged_seconds.value())
        moving=bool(self.term.get('waves'))
        if self.term.get('native_moves_preserved'):
            moving=moving or any(len(row)>2 and row[0] in (1,2,3) and backend().is_ascii_move_code(str(row[2] or '')) and not backend().is_meeting_code(str(row[2] or '')) for row in self.legacy.subjects['이동수업'].iter_rows(min_row=2,values_only=True))
        budget=solver_time_budget(self.legacy.settings,cfg,self.legacy.preset.currentIndex(),{k:w.value() for k,w in self.legacy.run_fields.items()},moving)
        self.time_summary.setText(f'탐색 설정 합계 {duration_text(budget["total"])} · 비교 {budget["rounds"]}안\n입력 점검(필요 시) {budget["check"]}초 + 이동 준비(필요 시) {budget["prepare"]}초 + 각 안 [이동 {budget["moving"]}초 + 첫 해 {budget["first"]}초 + 일반 탐색 {budget["short_total"]+budget["long"]}초 + 채점 최대 {budget["score"]+(3 if moving else 0)}초]')
        started=getattr(self,'_workflow_started',None)
        if started is not None:
            elapsed=(time.monotonic() if running or preparing else self._workflow_ended or time.monotonic())-started
            self.legacy.elapsed.setText(f'실제 경과 {duration_text(elapsed)} · 준비·모델 생성·탐색·저장 포함')
        self.finish_button.setEnabled(running and not getattr(self.legacy,'run_kind',False) and not self._finish_requested)
        if self._finish_requested and running:
            self.solution_state.setText('중단 요청 처리 중 · 완성 해가 있으면 검증 후 저장합니다. 현재 계산 종료와 채점·파일 저장까지 잠시 기다려 주세요.')
        elif preparing:self.solution_state.setText('이동수업 배치 준비 중 · 아직 새 전체 시간표는 없습니다. 취소하려면 위의 준비·편성 중단을 누르세요.')
        elif running:self.solution_state.setText('완성 시간표 확보 · 지금 중단하면 현재까지 찾은 최선의 완성 결과를 검증 후 저장합니다.' if self._has_feasible else '아직 새 전체 시간표를 찾지 못했습니다. 지금 중단하면 새 결과 엑셀은 저장하지 않습니다.')
        elif started is None:self.solution_state.setText('실행 중 완성 시간표를 찾으면 중단하고 저장할 수 있습니다. 미완성 배치는 완성 결과로 저장하지 않습니다.')

    def finish_current_result(self):
        if not (self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning):return
        self._finish_requested=True;self.legacy.stop();self.update_solver_runtime()

    def process_done(self,code,status):
        result=super().process_done(code,status);self._workflow_ended=time.monotonic()
        if self._finish_requested:
            text='중단 · 현재 최선 결과 저장 완료. 결과 엑셀은 선택한 결과 폴더에 저장했습니다. 입력·결과를 함께 보관하려면 연간 작업도 저장하세요.' if code==0 else '중단 완료 · 새 전체 시간표가 없어 결과를 저장하지 않았거나 저장 검증에 실패했습니다. 기존 입력·결과는 유지합니다. 실행 기록을 확인하세요.'
            self.status.setText(text);self.solution_state.setText(text)
        else:self.solution_state.setText('편성 완료 · 결과 엑셀 저장 완료.' if code==0 else '실행 종료 · 결과 상태와 실행 기록을 확인하세요.')
        self.update_solver_runtime();return result

    def open_path(self,path):
        if not self.confirm_work_change():return False
        candidate=load_annual(path,self.legacy.tmp);old=self.annual;oldpath=self.path;oldsem=self.semester
        try:
            self.annual=candidate;self.semester=int(candidate.get('active',1));self.loading=False;self.restore_active()
        except Exception:
            self.annual=old;self.path=oldpath;self.semester=oldsem;self.loading=False;self.restore_active();raise
        self.path=str(path);self.changed=False;self.preview_data=None;self.sisu_path.clear();self.term_box.blockSignals(True);self.term_box.setCurrentIndex(self.semester-1);self.term_box.blockSignals(False);self.nav.setCurrentRow(1);self.setWindowTitle(Path(path).name+' · 만두 시간표만들기 4.0');self._guided_state();return True

    def apply_sisu(self):
        self.ensure_idle();self.read_sisu()
        if not self.confirm_work_change():return False
        candidate=new_annual();import_sisu(candidate,self.preview_data,{g:s.value() for g,s in self.import_classes.items()});old=self.annual;oldpath=self.path
        try:self.annual=candidate;self.path=None;self.restore_active()
        except Exception:self.annual=old;self.path=oldpath;self.loading=False;self.restore_active();raise
        self.mark();self.preview_data=None;self.sisu_path.clear();self.nav.setCurrentRow(1);self._guided_state();self.status.setText('새 연간 작업을 만들었습니다. 저장할 때 새 파일 이름을 지정합니다.');return True

    def run(self):
        if not getattr(self,'_guided_ready',False):return super().run()
        self.start_preparation(True)

    def font_dialog(self):
        value, ok = QInputDialog.getItem(self, '화면 글자 크기', '글자 크기', ['9pt', '10pt', '11pt'], max(0, self._font_points-9), False)
        if ok:
            self._windows_set_font(int(value[:-2]))
            self._guided_style()

    def personal_options(self):
        value, ok = QInputDialog.getItem(self, '개인 시간표 엑셀', 'A4 한 장당 학생 수', ['6명', '8명'], self.per_page.currentIndex(), False)
        if ok:
            self.per_page.setCurrentIndex(0 if value == '6명' else 1)

    def _sync_result_files(self):
        if not hasattr(self, 'result_files'):
            return
        selected = getattr(self.legacy, 'result_path', None)
        self.result_files.blockSignals(True)
        self.result_files.clear()
        paths = [p for p in self.legacy.result_paths if Path(p).is_file()]
        if not paths:
            self.result_files.addItem('아직 편성한 결과가 없습니다.', None)
        else:
            for path in paths:
                self.result_files.addItem(Path(path).name, path)
            self.result_files.setCurrentIndex(max(0, self.result_files.findData(selected)))
        self.result_files.blockSignals(False)

    def select_result_file(self, *args):
        path = self.result_files.currentData()
        if path:
            self.guarded(lambda: self.legacy.show_result(path))

    def guided_show_result(self, path):
        self._student_audit = None
        result = self._legacy_show_result(path)
        if getattr(self.legacy,'result_wb',None) is not None:
            compact_result_display(self.legacy.result_wb);self.legacy.preview_result()
        if self._guided_ready:
            self._sync_result_files()
            self._refresh_student_audit()
        return result

    def _refresh_student_audit(self):
        if not hasattr(self, 'result_validation'):
            return None
        path = getattr(self.legacy, 'result_path', None)
        if not path or not Path(path).is_file():
            self.result_validation.setText('편성 결과가 없습니다. 5단계에서 시간표를 만들거나 결과 엑셀을 여세요.')
            return None
        if self._student_audit is None:
            try:
                self._student_audit = student_timetable_audit(self.term, path, self.legacy.table, self.legacy.subjects)
            except Exception as error:
                self._student_audit = dict(available=True, rows=[], details=[], schedules={}, issues=[dict(detail=str(error))], note=str(error))
        audit = self._student_audit
        book = getattr(self.legacy, 'result_wb', None)
        credits = '반별 학점 기준 미확인'
        if book is not None and '반별학점검증' in book:
            statuses = [r[10] for r in list(book['반별학점검증'].values)[3:] if len(r)>10 and r[0]]
            credits = f'반별 학점 {len(statuses)}반 · 오류 {statuses.count("오류")}반'
            if '자료 부족' in statuses:
                credits += f' · 기준 미확인 {statuses.count("자료 부족")}반'
        student_text = f'학생 {len(audit["rows"])}명 · 개인 검증 오류 {len(audit["issues"])}건' if audit['available'] else audit['note']
        if any(r[-1] == '자료 부족' for r in audit['rows']):
            student_text += ' · 일부 기준 자료 부족'
        signature = str(self.term.get('result_signature', ''))
        stale = signature.startswith('stale:') or bool(signature and signature != work_signature(self.term, self.legacy.table, self.legacy.subjects))
        prefix = '입력이 바뀐 이전 결과 · 재편성 필요  |  ' if stale else ''
        self.result_validation.setText(prefix + credits + '  |  ' + student_text)
        self.result_validation.setToolTip(audit['note'])
        return audit

    def guided_result_targets(self, *args):
        kind = self.legacy.result_type.currentText()
        if kind not in ('학생', '학생검증'):
            return self._legacy_result_targets(*args)
        audit = self._refresh_student_audit()
        box = self.legacy.result_target
        box.blockSignals(True)
        box.clear()
        if kind == '학생':
            for student in sorted(self.term.get('students', []), key=lambda s: (int(s['grade']), int(s['home']), int(s['number']))):
                if int(student['grade']) in (2, 3):
                    box.addItem(f'{student["promoted_id"]} {student["name"]}', str(student['id']))
        elif audit and audit['available']:
            box.addItem('학생별 요약', 'rows')
            box.addItem('오류 위치·원인', 'details')
            box.addItem('과목별 시수', 'courses')
        else:
            box.addItem('학생 자료 없음 · 미실시', 'none')
        box.blockSignals(False)
        self.guided_result_preview()

    def guided_result_preview(self, *args):
        kind = self.legacy.result_type.currentText()
        if kind not in ('학생', '학생검증'):
            if hasattr(self, 'student_issue_detail'):
                self.student_issue_detail.hide()
            self.legacy.result_grid.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
            self.legacy.result_grid.verticalHeader().setSectionResizeMode(QHeaderView.Stretch)
            return self._legacy_result_preview(*args)
        audit = self._refresh_student_audit()
        grid = self.legacy.result_grid
        grid.clear()
        self.student_issue_detail.setVisible(kind == '학생검증' and self.legacy.result_target.currentData() == 'details')
        if not audit or not audit['available']:
            grid.setRowCount(0)
            return
        key = self.legacy.result_target.currentData()
        if kind == '학생':
            periods=max(self.term['grade_periods'][str(next(s['grade'] for s in self.term['students'] if s['id']==key))].values()) if key else 7
            grid.setRowCount(periods)
            grid.setColumnCount(5)
            grid.setHorizontalHeaderLabels(list(DAYS))
            grid.setVerticalHeaderLabels([f'{i}교시' for i in range(1, periods+1)])
            for slot, lesson in audit['schedules'].get(key, {}).items():
                text=str(lesson.get('subject') or '')+'\n'+' · '.join(str(lesson.get(k) or '') for k in ('teacher','room') if lesson.get(k))
                cell=item(text,False);cell.setToolTip(text);grid.setItem(slot[1]-1,DAYS.index(slot[0]),cell)
            for r in range(periods):
                grid.setRowHeight(r, 66)
        else:
            head = {'rows': ['학번', '이름', '학급', '선택과목 수', '예정', '실제', '중복', '문제 수', '판정'],
                    'details': ['학번', '이름', '학급', '문제', '시간', '과목', '원인', '수정 위치'],
                    'courses': ['학번', '이름', '학급', '과목', '예정', '실제', '차이', '판정']}.get(key, [])
            rows = audit.get(key, [])
            grid.setColumnCount(len(head))
            grid.setRowCount(len(rows))
            grid.setHorizontalHeaderLabels(head)
            for r, row in enumerate(rows):
                grid.setRowHeight(r, 70 if key == 'details' else 36)
                for c, value in enumerate(row):
                    cell = item(value, False)
                    cell.setToolTip(str(value or ''))
                    grid.setItem(r, c, cell)
        grid.setWordWrap(True)
        grid.setTextElideMode(Qt.ElideNone)
        grid.verticalHeader().setSectionResizeMode(QHeaderView.Fixed)
        grid.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        if kind == '학생검증' and key == 'details':
            for c, width in ((0, 78), (1, 85), (2, 55), (3, 100), (4, 65), (5, 145), (6, 320), (7, 220)):
                grid.horizontalHeader().setSectionResizeMode(c, QHeaderView.Interactive)
                grid.setColumnWidth(c, width)
            if grid.rowCount():
                grid.setCurrentCell(0, 0)
            self.show_student_issue_detail(0 if grid.rowCount() else -1)

    def show_student_issue_detail(self, row, column=0, previous_row=-1, previous_column=-1):
        if not hasattr(self, 'student_issue_detail'):
            return
        audit = self._student_audit
        if self.legacy.result_type.currentText() != '학생검증' or self.legacy.result_target.currentData() != 'details' or not audit:
            return
        details = audit.get('details', [])
        if 0 <= row < len(details):
            rec = details[row]
            self.student_issue_detail.setPlainText(f'{rec[0]} {rec[1]} · {rec[2]} · {rec[3]} {rec[4]} {rec[5]}\n원인: {rec[6]}\n수정 위치: {rec[7]}')
        else:
            self.student_issue_detail.setPlainText('오류 행을 선택하면 전체 원인과 수정 위치가 표시됩니다.')

    def mark(self):
        self._student_audit = None
        return super().mark()

    def edit_selected_result(self):
        path = getattr(self.legacy, 'result_path', None)
        if not path:
            raise ValueError('수정할 결과를 먼저 선택하세요.')
        self.legacy.result_to_fixed(path)
        self.nav.setCurrentRow(5)

    def export_result_copy(self):
        src = getattr(self.legacy, 'result_path', None)
        if not src or not Path(src).is_file():
            self.error(ValueError('저장할 편성 결과를 먼저 선택하세요.'))
            return
        path, _ = QFileDialog.getSaveFileName(self, '선택한 결과 엑셀 저장', f'{self.annual["school"]}_{self.semester}학기_시간표.xlsx', 'Excel (*.xlsx)')
        if path:
            if not path.lower().endswith('.xlsx'):
                path += '.xlsx'
            import shutil
            def export():
                book = load_workbook(src)
                try:
                    compact_result_display(book)
                    audit = write_student_timetable_audit(book, self.term, self.legacy.table, self.legacy.subjects)
                    backend().atomic_save(book, path, False)
                finally:
                    book.close()
                self.status.setText('결과 엑셀 저장 완료' + (f' · 학생 검증 오류 {len(audit["issues"])}건: 검증 시트를 확인하세요.' if audit['available'] else ' · 학생 자료 없음: 개인 검증 미실시'))
            self.guarded(export)

    def personal(self):
        self.stash()
        if str(self.term.get('result_signature', '')).startswith('stale:'):
            raise ValueError(self.term.get('result_stale_reason') or '수업 구성이 바뀌었습니다. 다시 편성한 뒤 저장하세요.')
        if self.term.get('result_signature') and self.term['result_signature'] != work_signature(self.term, self.legacy.table, self.legacy.subjects):
            raise ValueError('현재 입력과 마지막 결과가 다릅니다. 다시 편성한 뒤 개인 시간표를 저장하세요.')
        src = getattr(self.legacy, 'result_path', None)
        if not src:
            raise ValueError('현재 학기의 편성 결과를 먼저 선택하세요.')
        self._student_audit = None
        audit = self._refresh_student_audit()
        if not audit or not audit['available']:
            raise ValueError('학생별 분반 연결 자료가 없습니다. 4단계에서 학생을 포함한 이동수업 파일을 가져오세요.')
        if audit['issues']:
            self.legacy.result_type.setCurrentText('학생검증')
            self.legacy.result_target.setCurrentIndex(1)
            raise ValueError('학생 개인 시간표 검증 오류가 있습니다. 결과 화면의 「학생검증 → 오류 위치·원인」을 먼저 확인하세요.')
        folder = QFileDialog.getExistingDirectory(self, '학생 개인 시간표 저장 폴더')
        if folder:
            files = export_personal(self.term, src, folder, 6 if self.per_page.currentIndex() == 0 else 8)
            self.status.setText('학생 검증 후 개인 시간표 저장 완료: ' + ' / '.join(Path(f).name for f in files))

    def workflow_busy(self):
        return bool(getattr(self,'_preparing',False) or (self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning) or getattr(self.legacy,'pending_run',None) is not None)

    def ensure_idle(self):
        if self.workflow_busy():raise ValueError('편성 준비·실행을 중단한 뒤 자료를 바꾸세요.')

    def confirm_work_change(self):
        self.ensure_idle()
        if not self.changed or self.test_mode:return True
        answer=QMessageBox.question(self,'현재 작업 보관','현재 작업을 저장한 뒤 바꿀까요?',QMessageBox.Save|QMessageBox.Discard|QMessageBox.Cancel,QMessageBox.Save)
        if answer==QMessageBox.Cancel:return False
        if answer==QMessageBox.Save:
            self.save()
            if self.changed:return False
        return True

    def edit_movement_table(self):
        self.ensure_idle();self.stash();dialog=MovementEditorDialog(self)
        if dialog.exec():self.install_movement_table(dialog.term)

    def install_movement_table(self,proposed):
        self.ensure_idle();a,b=backend().copy_book(self.legacy.table),backend().copy_book(self.legacy.subjects);proposed=materialize_fixed_homes(copy.deepcopy(proposed),a,b);validate_moves(proposed,require_teachers=False);audit=choice_structure_audit(proposed,self.annual.get('sisu_source',{}))
        proposed['choice_structure_issues']=audit['issues']
        proposed['choice_rules']=audit['rules'];proposed['moves_dirty']=True;proposed['assignment_needs_seed']=True;proposed.pop('native_moves_preserved',None);invalidate_structural_result(proposed,'선택과목 수업표가 바뀌었습니다. 다시 편성하세요.');encode_books(proposed,a,b);self.annual['terms'][str(self.semester)]=proposed;self.restore_active();self.mark();self.nav.setCurrentRow(3);self.status.setText('수업표 적용 완료 · 본반별 차수·학점 확인 · 담당을 입력하거나 전체 자동 배정하세요.')

    def show_choice_audit(self):
        audit=choice_structure_audit(self.term,self.annual.get('sisu_source',{}));d=QDialog(self);d.setWindowTitle('본반별 선택 차수·학점 검증');v=QVBoxLayout(d);v.addWidget(ui_note('이동 참여와 운영 교실을 따로 셉니다. 분리 차수와 본반 전환을 포함합니다.'))
        tabs=QTabWidget();v.addWidget(tabs)
        for title,heads,rows in [('본반별',['본반','선택군','필수 차수','이동','본반 전환','기준 학점','입력 학점','판정'],audit['rows']),('과목별',['학년','과목','기준 분반','입력 분반','판정'],audit['sections'])]:
            grid=QTableWidget(len(rows),len(heads));grid.setHorizontalHeaderLabels(heads);grid.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
            for r,row in enumerate(rows):
                for c,val in enumerate(row):grid.setItem(r,c,item(val,False))
            tabs.addTab(grid,title)
        v.addWidget(ui_note('\n'.join(audit['issues'][:8]) if audit['issues'] else '현재 수업표 기준 검사 완료. 학생 개인 수강 가능성과 정원은 학생 연결 때 별도로 검사합니다.'));d.resize(1030,640);d.exec()

    def link_students(self):
        self.ensure_idle();self.stash();path=getattr(self.legacy,'result_path',None)
        if not path:raise ValueError('연결할 완성 결과를 먼저 선택하세요.')
        signature=str(self.term.get('result_signature') or '')
        if not signature or signature!=work_signature(self.term,self.legacy.table,self.legacy.subjects):raise ValueError('현재 입력과 연결된 완성 결과를 선택하세요. 다른 결과 참고 파일에는 학생을 확정할 수 없습니다.')
        before=work_signature(self.term,self.legacy.table,self.legacy.subjects);dialog=StudentLinkDialog(self)
        if dialog.exec() and dialog.proposed:
            if before!=work_signature(dialog.proposed,self.legacy.table,self.legacy.subjects):raise RuntimeError('학생 연결 중 학교 수업 구조 변경을 차단했습니다.')
            self.annual['terms'][str(self.semester)]=dialog.proposed;self._student_audit=None;self.mark();self._guided_state();self.guided_result_targets();self._refresh_student_audit();self.status.setText('학생 연결 완료 · 교사·시간·교실 유지 · 연간 작업도 저장하세요.')

    def start_preparation(self,run=True):
        self.ensure_idle();self._workflow_started=time.monotonic();self._workflow_ended=None;self._finish_requested=False;self._has_feasible=False;self.stash();self.fill_normal();self.validate_allocations()
        a,b=backend().copy_book(self.legacy.table),backend().copy_book(self.legacy.subjects);proposed=materialize_fixed_homes(copy.deepcopy(self.term),a,b);ensure_choice_metadata(proposed)
        if getattr(self,'_fresh_requested',False):
            clear_normal_positions(a,b);proposed['seed_context']='';proposed['placement_mode']='fresh';invalidate_structural_result(proposed,'전체 새 편성 준비')
        self._preparing=True;self._prepare_run=run;self.nav.setCurrentRow(4);self.solver_mode.setCurrentIndex(1 if run else 0);self.legacy.check_timer.stop();self.status.setText('이동수업 배치 준비 중 · 취소할 수 있습니다.');self._guided_state()
        worker=MovementPreparationWorker(proposed,a,b,copy.deepcopy(self.annual.get('sisu_source',{})),history_context(self.annual,self.semester),max(20,self.staged_seconds.value()));worker.setParent(self);self._prep_worker=worker;worker.completed.connect(self.preparation_done);worker.failed.connect(self.preparation_failed);worker.finished.connect(worker.deleteLater);worker.start()

    def preparation_done(self,payload):
        worker=self._prep_worker
        if worker.cancel_event.is_set():return self.preparation_failed('준비를 중단했습니다. 입력과 이전 배치는 유지했습니다.')
        t,a,b=payload;self.annual['terms'][str(self.semester)]=t;self.legacy.table,self.legacy.subjects=a,b;self.legacy.settings=backend().read_settings(a)[0];self.legacy.rebuild();self._preparing=False;self._prep_worker=None;self.mark();self._guided_state()
        if self._prepare_run:self.legacy.start(False,False)
        else:self.legacy.begin_check();self.status.setText('입력 점검 중 · 선택과목 수업 구조와 개인 연결을 확인합니다.')

    def preparation_failed(self,message):
        self._preparing=False;self._prep_worker=None;self._workflow_ended=time.monotonic();self._guided_state();self.solution_state.setText(message);self.error(ValueError(message))

    def cancel_preparation(self):
        if getattr(self,'_preparing',False) and getattr(self,'_prep_worker',None):self._prep_worker.cancel();self.status.setText('준비 중단 요청 · 입력과 이전 결과를 유지합니다.')
        else:self.finish_current_result()

    def preflight(self):
        if not getattr(self,'_guided_ready',False):return super().preflight()
        self.start_preparation(False)

    def export_native(self):
        self.ensure_idle();self.stash();path,_=QFileDialog.getSaveFileName(self,'현재 선택한 결과 편집 파일',f'{self.annual["school"]}_{self.semester}학기.mandu','시간표 (*.mandu)')
        if not path:return
        a=backend().copy_book(self.legacy.table);b=backend().copy_book(self.legacy.subjects);result=getattr(self.legacy,'result_path',None)
        if result:
            book=load_workbook(result)
            try:
                if '고정배치' not in book:raise ValueError('선택한 결과에 고정배치 원본이 없습니다.')
                ws=a['Sheet1'];ws.delete_rows(1,ws.max_row)
                for row in book['고정배치'].values:ws.append(row)
            finally:book.close()
        backend().save_project(path,a,b,dict(generator='만두4.0',semester=self.semester),backup=True);self.status.setText('선택한 결과의 고정배치와 현재 수업 연결을 저장했습니다.')

    def import_native_path(self,path):
        if not self.confirm_work_change():return False
        E=backend();a,b,meta=E.load_project(path);settings=E.read_settings(a)[0];settings['semester']=self.semester;E.write_settings(a,settings);t=empty_term(self.semester,settings['class_counts']);t['settings']=settings;t['roster']=[dict(id=uid(),name=r['name'],bucket=roster_bucket(r),target=r.get('target') or 19,childcare=r.get('childcare','없음'),childcare_days=r.get('childcare_days',''),link='',auto_link=True,note=r.get('note','')) for r in E.read_roster(b)[0]]
        materialize_native_waves(t,a,b);encode_books(t,a,b)
        if (self.annual.get('school'),self.annual.get('year'))!=(settings['school_name'],settings['year']):self.annual=new_annual();self.annual['active']=self.semester
        self.annual['terms'][str(self.semester)]=t;self.annual['school']=settings['school_name'];self.annual['year']=settings['year'];self.path=None;self.restore_active();self.mark();self.nav.setCurrentRow(2);self.status.setText('기존 시간표를 가져왔습니다. 이동수업 구성은 보존합니다.')

    def closeEvent(self,event):
        if getattr(self,'_preparing',False):self.cancel_preparation();event.ignore();return
        return super().closeEvent(event)


    def run_fresh(self):
        self.ensure_idle();self._fresh_requested=True
        try:return self.start_preparation(True)
        finally:self._fresh_requested=False

    def open(self):
        
        if self.workflow_busy():self.error(ValueError('편성 준비·실행을 중단한 뒤 다른 작업을 여세요.'));return
        path,_=QFileDialog.getOpenFileName(self,'연간 작업 열기','','연간 시간표 (*.manduy)')
        if path:self.guarded(lambda:self.open_path(path))


    def save(self):
        if getattr(self,'_guided_ready',False) and self.workflow_busy():self.error(ValueError('편성 준비·실행을 마친 뒤 작업을 저장하세요.'));return
        return super().save()


# 블록타임: 주당 3시수=2+1, 4시수=2+2. 기본은 기존 하루 1회.
BLOCK_TIME_SHEET='블록타임설정'
BLOCK_PATTERNS={'2+1':(2,1),'2+2':(2,2)}

def block_config(table):
    cfg=read_json_sheet(table,BLOCK_TIME_SHEET,dict(schema=1,normal=[],moving={}))
    if cfg.get('schema')!=1:raise ValueError('지원하지 않는 블록타임 설정 버전입니다.')
    cfg.setdefault('normal',[]);cfg.setdefault('moving',{})
    return cfg

def normal_block_map(table):
    result={}
    for row in block_config(table)['normal']:
        key=(integer(row['grade'],'블록 학년',1,3),integer(row['home'],'블록 본반',1,60),str(row['subject']))
        if row['pattern'] not in BLOCK_PATTERNS:raise ValueError('블록타임은 2+1 또는 2+2만 지원합니다.')
        if key in result:raise ValueError('중복된 블록타임 과목 설정입니다: '+str(key))
        result[key]=row['pattern']
    return result

def block_pair_slots(slots,settings,grade,bounds):
    at={(i['day'],i['period']):i['slot_id'] for i in slots};lunch=int(settings.get('lunch_after',4));pairs=[]
    for i in slots:
        day,p=i['day'],i['period'];limit=bounds.get(str(grade),settings['periods']).get(day,0)
        if p==lunch or p+1>limit:continue
        other=at.get((day,p+1))
        if other is not None:pairs.append((i['slot_id'],other))
    return pairs

def apply_normal_block_constraints(model,x,puzzles,slots):
    E=backend();data=getattr(E,'BLOCK_DATA',None)
    if not data or not puzzles:return
    groups=defaultdict(list)
    for p in puzzles:groups[p['grade'],p['class'],p['subject']].append(p)
    info={i['slot_id']:i for i in slots};bounds=read_json_sheet(data['wb'],'연간이동구조',{}).get('grade_periods',{})
    for n,(key,pattern) in enumerate(normal_block_map(data['wb']).items()):
        ps=groups.get(key,[])
        if not ps:continue
        parts=BLOCK_PATTERNS[pattern];by_teacher=defaultdict(list)
        for p in ps:by_teacher[p['teacher']].append(p['id'])
        cover=defaultdict(list);starts=defaultdict(list);pairs=[];singles=[]
        for ti,(teacher,ids) in enumerate(sorted(by_teacher.items())):
            limit=bounds.get(str(key[0]),data['settings']['periods'])
            available={s for pid,s in x if pid in ids and info[s]['period']<=limit.get(info[s]['day'],0)}
            for a,b in block_pair_slots(slots,data['settings'],key[0],bounds):
                if a not in available or b not in available:continue
                v=model.NewBoolVar(f'block_n{n}_t{ti}_{a}_{b}');pairs.append(v)
                cover[teacher,a].append(v);cover[teacher,b].append(v);starts[info[a]['day']].append(v)
            if 1 in parts:
                for s in available:
                    v=model.NewBoolVar(f'block_single_{n}_{ti}_{s}');singles.append(v);cover[teacher,s].append(v);starts[info[s]['day']].append(v)
            for i in slots:
                s=i['slot_id'];model.Add(sum(x.get((pid,s),0) for pid in ids)==sum(cover[teacher,s]))
        model.Add(sum(pairs)==parts.count(2));model.Add(sum(singles)==parts.count(1))
        for values in starts.values():model.Add(sum(values)<=1)

def moving_block_specs(table,units=None):
    meta=read_json_sheet(table,'연간이동구조',{});cfg=block_config(table);groups=defaultdict(list)
    unit_for={(u['grade'],code):u['id'] for u in units or [] for code in u['codes']}
    for n,o in enumerate(meta.get('occurrences',[])):
        if o['wave'] not in cfg['moving']:continue
        ident=unit_for.get((o['grade'],o['code'])) if units is not None else n
        if ident is not None:groups[o['wave']].append((ident,o))
    return [dict(wave=wid,pattern=cfg['moving'][wid],members=members) for wid,members in groups.items()]

def apply_moving_block_constraints(model,y,specs,slots,settings,bounds):
    info={i['slot_id']:i for i in slots}
    for n,spec in enumerate(specs):
        parts=BLOCK_PATTERNS[spec['pattern']];members=spec['members'];cover=defaultdict(list);starts=defaultdict(list);pairs=[];singles=[]
        def signature(o):return tuple(sorted((s['id'],s['subject'],int(s['room']),s['teacher']) for s in o['sections']))
        for u,o in members:
            for v,other in members:
                if u==v or signature(o)!=signature(other):continue
                for a,b in block_pair_slots(slots,settings,o['grade'],bounds):
                    if (u,a) not in y or (v,b) not in y:continue
                    var=model.NewBoolVar(f'block_m{n}_{u}_{v}_{a}');pairs.append(var)
                    cover[u,a].append(var);cover[v,b].append(var);starts[info[a]['day']].append(var)
            if 1 in parts:
                for i in slots:
                    s=i['slot_id']
                    if (u,s) not in y:continue
                    var=model.NewBoolVar(f'block_msingle_{n}_{u}_{s}');singles.append(var);cover[u,s].append(var);starts[i['day']].append(var)
            for i in slots:
                s=i['slot_id'];model.Add(y.get((u,s),0)==sum(cover[u,s]))
        model.Add(sum(pairs)==parts.count(2));model.Add(sum(singles)==parts.count(1))
        for values in starts.values():model.Add(sum(values)<=1)

def add_block_residual_constraints(model,y,d,plan,puzzles):
    """이동수업을 먼저 놓을 때도 설정한 일반수업의 연속 두 칸을 남긴다."""
    E=backend();configured=normal_block_map(d['wb']);ps=[p for p in puzzles if (p['grade'],p['class'],p['subject']) in configured]
    if not ps:return
    x={};classes=defaultdict(list);teachers=defaultdict(list);facility=[defaultdict(list) for _ in E.FACILITY_RULES];fixed=list(E.FIXED_SUBJECT_CELLS)
    for p in ps:
        key=p['grade'],p['class'],p['subject'];values=[]
        for s in plan['candidates'][p['id']]:
            if plan['busy'][p['teacher'],s] or E.childcare_blocked(p['teacher'],s) or (p['teacher'],p['grade'],p['class'],s) in E.TABLE_CLASS_TEACHER_BLOCKS:continue
            if any(f['slot']==s and ((f['grade'],f['cls'])==key[:2] or f.get('teacher')==p['teacher']) and (f['grade'],f['cls'],f['subject'])!=key for f in fixed):continue
            v=model.NewBoolVar(f'block_reserve_{p["id"]}_{s}');x[p['id'],s]=v;values.append(v);classes[p['grade'],p['class'],s].append(v);teachers[p['teacher'],s].append(v)
            for n,rule in enumerate(E.FACILITY_RULES):
                if E.facility_match_puzzle(rule,p):facility[n][s].append(v)
        model.Add(sum(values)==1)
    apply_normal_block_constraints(model,x,ps,d['slots'])
    for (g,c,s),values in classes.items():
        moving=[y[u['id'],s] for u in plan['units'] if u['grade']==g and (c in u['cells'] or c in u['rooms']) and (u['id'],s) in y];model.Add(sum(values)+sum(moving)<=1)
    for (teacher,s),values in teachers.items():
        moving=[y[u['id'],s] for u in plan['units'] if teacher in u['teachers'] and (u['id'],s) in y];model.Add(sum(values)+sum(moving)<=1)
    for f in fixed:
        key=f['grade'],f['cls'],f['subject']
        if key in configured:model.Add(sum(x.get((p['id'],f['slot']),0) for p in ps if (p['grade'],p['class'],p['subject'])==key and (not f.get('teacher') or p['teacher']==f['teacher']))==1)
    occurrences=read_json_sheet(d['wb'],'연간이동구조',{}).get('occurrences',[])
    for n,rule in enumerate(E.FACILITY_RULES):
        if rule.get('max') is None or not facility[n]:continue
        count_by_unit={u['id']:sum(bool(E.facility_match_puzzle(rule,dict(grade=o['grade'],subject=sec['subject'],subject_group=canonical_subject_department(sec['bucket']),teacher=sec['teacher']))) for o in occurrences if o['grade']==u['grade'] and o['code'] in u['codes'] for sec in o['sections']) for u in plan['units']}
        for s,values in facility[n].items():
            moving=[]
            for u in plan['units']:
                if (u['id'],s) not in y:continue
                count=count_by_unit[u['id']]
                if count:moving.append(count*y[u['id'],s])
            model.Add(sum(values)+sum(moving)+plan['facility_fixed'][n].get(s,0)<=rule['max'])

_block_compile_moves=compile_moves
def compile_moves(term,table,subjects):
    # 원본 시수·교사·분반 ID를 보존한다.
    cfg=block_config(table);cfg['moving']={w['id']:w['block_pattern'] for w in effective_moving_waves(term['waves']) if w.get('block_pattern')}
    write_json_sheet(table,BLOCK_TIME_SHEET,cfg)
    return _block_compile_moves(term,table,subjects)

_block_structured_plan=structured_move_plan
def structured_move_plan(d,grades):
    plan=_block_structured_plan(d,grades)
    if not plan.get('structured'):return plan
    plan['block_specs']=moving_block_specs(d['wb'],plan['units']);plan['block_slots']=d['slots'];plan['block_settings']=d['settings'];plan['block_bounds']=read_json_sheet(d['wb'],'연간이동구조',{}).get('grade_periods',{})
    blocked_units={u for spec in plan['block_specs'] for u,o in spec['members']}
    plan['day_rules']=[[u for u in members if u not in blocked_units] for members in plan['day_rules']]
    return plan

_block_structure_links=add_structure_links
def add_structure_links(model,y,plan,x=None,puzzles=None):
    _block_structure_links(model,y,plan,x,puzzles)
    if plan.get('block_specs'):apply_moving_block_constraints(model,y,plan['block_specs'],plan['block_slots'],plan['block_settings'],plan['block_bounds'])

def block_pattern_errors(pattern,items,settings,grade,bounds,partial=False):
    """items: (day, period, teacher/section signature). 솔버와 독립적으로 검증한다."""
    if pattern not in BLOCK_PATTERNS:return ['지원하지 않는 운영 형태']
    days=defaultdict(list)
    for day,p,teacher in items:
        if day not in settings['periods'] or p<1 or p>bounds.get(str(grade),settings['periods']).get(day,0):return ['해당 학년 수업일·교시 범위 이탈']
        days[day].append((p,teacher))
    errors=[];parts=sorted(BLOCK_PATTERNS[pattern]);counts=sorted(map(len,days.values()))
    if not partial and counts!=parts:errors.append('서로 다른 이틀의 '+pattern+' 운영 형태 불일치')
    if partial and (len(days)>2 or any(n>2 for n in counts)):errors.append('고정 수업이 블록 운영의 이틀·하루 2시간 범위를 초과')
    for day,rows in days.items():
        rows=sorted(rows)
        if len(rows)==2:
            if rows[1][0]!=rows[0][0]+1:errors.append(day+'요일 두 시간이 연속하지 않음')
            if rows[0][0]==int(settings.get('lunch_after',4)):errors.append(day+'요일 점심시간을 넘는 연강')
            if rows[0][1] and rows[1][1] and rows[0][1]!=rows[1][1]:errors.append(day+'요일 연강 중 담당 교사·교실 변경')
    if partial and pattern=='2+1' and sum(n==2 for n in counts)>1:errors.append('2+1에 2시간 묶음이 두 번 고정됨')
    return errors

def block_input_issues(d):
    E=backend();out=[];normals=normal_block_map(d['wb']);bounds=read_json_sheet(d['wb'],'연간이동구조',{}).get('grade_periods',{})
    def add(label,message):out.append(E.issue('치명적','블록타임 설정',label+': '+message,'table',BLOCK_TIME_SHEET,'','블록타임 설정·담당 시수·고정 교시를 확인하세요.'))
    for key,pattern in normals.items():
        label=f'{key[0]}학년 {key[1]}반 {key[2]}';hours=d.get('subject_hours',{}).get(key,{})
        if sum(hours.values())!=sum(BLOCK_PATTERNS[pattern]):add(label,pattern+'은 주당 '+str(sum(BLOCK_PATTERNS[pattern]))+'시수 과목에만 적용합니다.');continue
        if sum(int(h)//2 for h in hours.values())<BLOCK_PATTERNS[pattern].count(2):add(label,'연강 두 시간을 같은 교사가 맡을 수 없는 시수 배분입니다.')
        fixed=[(f['day'],f['period'],f.get('teacher')) for f in d.get('fixed_subjects',[]) if (f['grade'],f['cls'],f['subject'])==key]
        for error in block_pattern_errors(pattern,fixed,d['settings'],key[0],bounds,True):add(label,error)
    cfg=block_config(d['wb']);allwaves={o['wave'] for o in read_json_sheet(d['wb'],'연간이동구조',{}).get('occurrences',[])}
    for wid,pattern in cfg['moving'].items():
        if pattern not in BLOCK_PATTERNS:raise ValueError('이동수업 블록타임은 2+1 또는 2+2만 지원합니다.')
        if wid not in allwaves:add('이동수업','삭제되거나 없는 차수의 블록 설정입니다. 수업표와 블록타임을 다시 확인하세요.')
    specs=moving_block_specs(d['wb']);patterns_by_sync=defaultdict(set)
    for spec in specs:
        members=spec['members'];pattern=spec['pattern'];label=read_json_sheet(d['wb'],'연간이동구조',{}).get('wave_labels',{}).get(spec['wave'],'이동수업')
        if len(members)!=sum(BLOCK_PATTERNS[pattern]):add(label,pattern+'과 주당 시수가 다릅니다.');continue
        vectors=Counter(tuple(sorted((s['id'],s['teacher'],s['room']) for s in o['sections'])) for u,o in members)
        if sum(n//2 for n in vectors.values())<BLOCK_PATTERNS[pattern].count(2):add(label,'같은 교사·분반·교실로 연속하는 두 회차를 만들 수 없습니다. 분반별 담당 시수 배분을 확인하세요.')
    for o in read_json_sheet(d['wb'],'연간이동구조',{}).get('occurrences',[]):patterns_by_sync[str(o['sync']).rsplit(':',1)[0]].add(cfg['moving'].get(o['wave'],''))
    for patterns in patterns_by_sync.values():
        if len(patterns)>1:add('동시수업 연결','연결된 행의 블록 운영 형태가 다릅니다. 연결된 묶음에 함께 설정하세요.')
    return out

def verify_block_assignment(d,puzzles,x,solver):
    E=backend();rows=[];groups=defaultdict(list);bounds=read_json_sheet(d['wb'],'연간이동구조',{}).get('grade_periods',{})
    for p in puzzles:
        for i in d['slots']:
            if (p['id'],i['slot_id']) in x and solver.Value(x[p['id'],i['slot_id']]):groups[p['grade'],p['class'],p['subject']].append((i['day'],i['period'],p['teacher']))
    failures=[]
    def check(kind,label,pattern,items,grade):
        errors=block_pattern_errors(pattern,items,d['settings'],grade,bounds)
        if errors:failures.extend(label+': '+e for e in errors)
        rows.append([kind,label,pattern,' / '.join(f'{day}{period}' for day,period,t in sorted(items,key=lambda a:(DAYS.index(a[0]),a[1]))),'통과' if not errors else '; '.join(errors)])
    for key,pattern in normal_block_map(d['wb']).items():check('고정·일반수업',f'{key[0]}학년 {key[1]}반 {key[2]}',pattern,groups[key],key[0])
    positions=occurrence_positions(d['wb']);meta=read_json_sheet(d['wb'],'연간이동구조',{})
    for spec in moving_block_specs(d['wb']):
        items=[]
        for u,o in spec['members']:
            if o['id'] in positions:
                day,p=positions[o['id']];sig=tuple(sorted((s['id'],s['teacher'],int(s['room'])) for s in o['sections']));items.append((day,p,sig))
        check('이동수업',str(spec['members'][0][1]['grade'])+'학년 '+meta.get('wave_labels',{}).get(spec['wave'],'이동 차수'),spec['pattern'],items,spec['members'][0][1]['grade'])
    if failures:raise RuntimeError('블록타임 결과 검증 실패: '+'; '.join(failures[:20]))
    return rows

_block_backend=backend
def backend():
    E=_block_backend()
    if getattr(E,'BLOCK_TIME_INSTALLED',False):return E
    E.BLOCK_TIME_INSTALLED=True;E.BLOCK_NORMAL={};E.BLOCK_DATA=None
    E.apply_normal_block_constraints=apply_normal_block_constraints
    E.add_structure_links=add_structure_links;E.move_structure=structured_move_plan
    oldload=E.load_inputs
    def load(a,b,engine):
        d=oldload(a,b,engine);engine.BLOCK_DATA=d;engine.BLOCK_NORMAL=normal_block_map(d['wb'])
        for key in engine.BLOCK_NORMAL:
            for day in DAYS:engine.BLOCK_SUBJECT_STATIC[key+(day,)]=2
        return d
    E.load_inputs=load
    oldfast=E.fast_check
    def fast(d):return oldfast(d)+block_input_issues(d)
    E.fast_check=fast
    oldverify=E.verify_assignment
    def verify(d,puzzles,x,solver):
        result=oldverify(d,puzzles,x,solver);verify_block_assignment(d,puzzles,x,solver);return result
    E.verify_assignment=verify
    oldwrite=E.write_result
    def write(d,status,solver,x,puzzles,report,penalty):
        rows=verify_block_assignment(d,puzzles,x,solver);path=oldwrite(d,status,solver,x,puzzles,report,penalty)
        if path:
            book=load_workbook(path)
            for name in (BLOCK_TIME_SHEET,'연간이동구조','블록타임검증'):
                if name in book:del book[name]
            write_json_sheet(book,BLOCK_TIME_SHEET,block_config(d['wb']))
            if '연간이동구조' in d['wb']:write_json_sheet(book,'연간이동구조',read_json_sheet(d['wb'],'연간이동구조',{}))
            ws=book.create_sheet('블록타임검증');ws.append(['수업 종류','대상','운영 형태','실제 배치','검증'])
            for row in rows:ws.append(row)
            if not rows:ws.append(['안내','블록타임 설정 없음','','','기존 하루 1회 규칙 적용'])
            E.style_sheet(ws);ws.column_dimensions['B'].width=55;ws.column_dimensions['D'].width=55;book.save(path);book.close()
        return path
    E.write_result=write
    return E

_block_validate_moves=validate_moves
def validate_moves(term,require_teachers=True):
    result=_block_validate_moves(term,require_teachers)
    bysync=defaultdict(set)
    for w in effective_moving_waves(term['waves']):
        pattern=w.get('block_pattern','')
        if pattern and (pattern not in BLOCK_PATTERNS or w['hours']!=sum(BLOCK_PATTERNS[pattern])):raise ValueError(wave_caption(w)+': 블록타임 형태와 주당 시수가 다릅니다.')
        bysync[w['sync']].add(pattern)
    if any(len(p)>1 for p in bysync.values()):raise ValueError('동시수업으로 연결된 행은 같은 블록타임 형태를 사용하세요. 블록타임 설정에서 연결된 묶음에 함께 적용할 수 있습니다.')
    return result

_block_materialize_native=materialize_native_waves
def materialize_native_waves(term,table,subjects):
    result=_block_materialize_native(term,table,subjects);cfg=block_config(table)
    for wave in term['waves']:
        if wave['id'] in cfg['moving']:wave['block_pattern']=cfg['moving'][wave['id']]
    return result

_block_wave_row_title=wave_row_title
def wave_row_title(wave):
    return _block_wave_row_title(wave)+('\n블록타임 '+wave['block_pattern'] if wave.get('block_pattern') else '')

class BlockTimeDialog(QDialog):
    def __init__(self,owner,tab=0):
        super().__init__(owner);self.owner=owner;self.proposed=copy.deepcopy(owner.term);self.cfg=block_config(owner.legacy.table);self.loading_blocks=True;self.setWindowTitle('블록타임 · 2+1 / 2+2');self.resize(940,610)
        v=QVBoxLayout(self);v.addWidget(ui_note('미술·과학 실험 등 필요한 과목에만 설정하거나, 함께 움직이는 선택군의 과목들을 같은 운영 형태로 맞추세요.\n2+1: 2시간 연강 + 다른 날 1시간 / 2+2: 서로 다른 이틀에 2시간 연강. 점심시간·수업일 경계는 넘지 않습니다. 3시간 연강은 지원하지 않습니다.'))
        self.tabs=QTabWidget();v.addWidget(self.tabs,1);self.normal=table(['학년','본반','과목','주당 시수','운영 형태'],[60,65,270,95,195]);self.moving=table(['학년','선택군·차수','함께 수업하는 과목','주당 시수','운영 형태'],[60,170,340,95,175]);self.normal.setSelectionMode(QAbstractItemView.ExtendedSelection);self.tabs.addTab(self.normal,'고정·일반수업 · 과목별');self.tabs.addTab(self.moving,'이동수업 · 행/연결 묶음별');self.tabs.setCurrentIndex(tab)
        self.normal_rows=[];keys=set();configured=normal_block_map(owner.legacy.table)
        for name in backend().subject_sheet_names(owner.legacy.subjects):
            for row in owner.legacy.subjects[name].iter_rows(min_row=2,values_only=True):
                if len(row)<6 or not row[2] or row[5]:continue
                key=(int(row[0]),int(row[4]),str(row[2]))
                if key in keys:continue
                keys.add(key);self.normal_rows.append((key,int(row[3])))
        # 남은 설정도 표시해 과목 삭제·이름 변경 뒤 사용자가 명시적으로 해제할 수 있게 한다.
        for key in configured:
            if key not in keys:self.normal_rows.append((key,0))
        self.normal.setRowCount(len(self.normal_rows))
        for r,(key,hours) in enumerate(self.normal_rows):
            for c,value in enumerate((*key,hours)):self.normal.setItem(r,c,item(value,False))
            self.normal.setCellWidget(r,4,self.pattern_box(hours,configured.get(key,'')))
        self.waves=effective_moving_waves(self.proposed['waves']);self.moving.setRowCount(len(self.waves))
        for r,w in enumerate(self.waves):
            for c,value in enumerate((w['grade'],wave_caption(w),', '.join(s['subject'] for s in w['sections']),w['hours'])):self.moving.setItem(r,c,item(value,False))
            box=self.pattern_box(w['hours'],w.get('block_pattern',''));self.moving.setCellWidget(r,4,box);box.currentIndexChanged.connect(lambda index,r=r:self.change_moving(r))
        v.addWidget(ui_note('여러 고정·일반수업에 적용하려면 행들을 선택하고 아래 버튼을 누르세요. 이동수업은 한 행의 모든 분반이 함께 움직이며, 다른 행과 동시수업으로 연결된 경우 그 행들도 함께 설정합니다.'))
        self.bulk_pattern=QComboBox();self.bulk_pattern.addItem('사용 안 함','');self.bulk_pattern.addItem('2+1','2+1');self.bulk_pattern.addItem('2+2','2+2');v.addWidget(ui_row(self.bulk_pattern,btn('선택한 일반수업에 함께 설정',lambda:owner.guarded(self.bulk_normal)),None))
        self.buttons=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);self.buttons.button(QDialogButtonBox.Ok).setText('설정 적용');self.buttons.button(QDialogButtonBox.Cancel).setText('취소');self.buttons.accepted.connect(lambda:owner.guarded(self.apply));self.buttons.rejected.connect(self.reject);v.addWidget(self.buttons);self.loading_blocks=False
        for r in range(self.normal.rowCount()):self.normal.cellWidget(r,4).currentIndexChanged.connect(lambda index,r=r:self.normal_notice(r))
    def pattern_box(self,hours,current):
        box=QComboBox();box.addItem('사용 안 함 · 하루 1시간','')
        for pattern,parts in BLOCK_PATTERNS.items():
            if sum(parts)==hours or pattern==current:box.addItem(pattern,pattern)
        box.setCurrentIndex(max(0,box.findData(current)));box.setProperty('previousPattern',current);return box
    def normal_notice(self,row):
        if self.loading_blocks:return
        box=self.normal.cellWidget(row,4)
        if box.currentData():
            key,hours=self.normal_rows[row]
            QMessageBox.information(self,'블록타임 적용 범위',f'{key[0]}학년 {key[1]}반 {key[2]}에만 {box.currentData()}을 설정합니다.\n미술·과학 실험처럼 필요한 특정 과목에만 설정하거나, 여러 과목을 함께 운영하려면 행들을 선택한 뒤 [선택한 일반수업에 함께 설정]을 사용하세요.\n점심시간·수업일 경계를 넘는 연강은 허용하지 않습니다.')
    def bulk_normal(self):
        rows=sorted({i.row() for i in self.normal.selectedIndexes()});pattern=self.bulk_pattern.currentData()
        if not rows:raise ValueError('함께 설정할 일반수업 행들을 먼저 선택하세요.')
        if any(pattern and self.normal_rows[r][1]!=sum(BLOCK_PATTERNS[pattern]) for r in rows):raise ValueError('선택한 모든 과목의 주당 시수가 운영 형태와 같아야 합니다.')
        self.loading_blocks=True
        try:
            for r in rows:self.normal.cellWidget(r,4).setCurrentIndex(self.normal.cellWidget(r,4).findData(pattern))
        finally:self.loading_blocks=False
    def change_moving(self,row):
        if self.loading_blocks:return
        wave=self.waves[row];box=self.moving.cellWidget(row,4);pattern=box.currentData();previous=box.property('previousPattern') or '';members=[(r,w) for r,w in enumerate(self.waves) if w['sync']==wave['sync']]
        labels='\n'.join(wave_caption(w)+': '+', '.join(s['subject'] for s in w['sections']) for r,w in members)
        if pattern and any(w['hours']!=sum(BLOCK_PATTERNS[pattern]) for r,w in members):
            self.owner.error(ValueError('연결된 행의 주당 시수가 달라 함께 적용할 수 없습니다. 수업표의 동시수업 연결을 먼저 확인하세요.'));self.set_pattern(box,previous);return
        message='블록타임은 필요한 특정 과목에만 적용하거나, 함께 움직이는 선택군을 같은 운영 형태로 맞출 때 사용합니다.\n이동수업은 한 과목만 따로 움직일 수 없어 아래 행의 모든 분반에 적용합니다. 과목 하나만 운영하려면 독립 수업 구조를 먼저 확인하세요.\n\n적용 대상:\n'+labels+'\n\n운영 형태: '+(pattern or '사용 안 함')+'\n점심시간·수업일 경계를 넘는 연강은 허용하지 않습니다.'
        reply=QMessageBox.question(self,'블록타임 적용 범위 확인',message,QMessageBox.Yes|QMessageBox.Cancel,QMessageBox.Cancel)
        if reply!=QMessageBox.Yes:self.set_pattern(box,previous);return
        for r,w in members:self.set_pattern(self.moving.cellWidget(r,4),pattern)
    @staticmethod
    def set_pattern(box,pattern):
        box.blockSignals(True);box.setCurrentIndex(max(0,box.findData(pattern)));box.setProperty('previousPattern',pattern);box.blockSignals(False)
    def apply(self):
        normals=[]
        for r,(key,hours) in enumerate(self.normal_rows):
            pattern=self.normal.cellWidget(r,4).currentData()
            if pattern:
                if sum(BLOCK_PATTERNS[pattern])!=hours:raise ValueError(str(key)+': 현재 시수와 블록 운영 형태가 다릅니다. 설정을 해제하거나 과목 시수를 확인하세요.')
                normals.append(dict(grade=key[0],home=key[1],subject=key[2],pattern=pattern))
        byid={w['id']:w for w in self.proposed['waves']};moving={}
        for r,w in enumerate(self.waves):
            pattern=self.moving.cellWidget(r,4).currentData()
            if pattern:byid[w['id']]['block_pattern']=pattern;moving[w['id']]=pattern
            else:byid[w['id']].pop('block_pattern',None)
        self.cfg=dict(schema=1,normal=normals,moving=moving);validate_moves(self.proposed,require_teachers=False);self.accept()

_BlockTimeGuidedWindow=GuidedWindow
class GuidedWindow(_BlockTimeGuidedWindow):
    def fill_normal(self):
        super().fill_normal()
        if not hasattr(self,'legacy'):return
        configured=normal_block_map(self.legacy.table);previous=self.normal_grid.blockSignals(True)
        try:
            for r,(name,row) in enumerate(getattr(self,'normal_refs',[])):
                ws=self.legacy.subjects[name]
                try:key=(int(ws.cell(row,1).value),int(ws.cell(row,5).value),str(ws.cell(row,3).value))
                except (ValueError,TypeError):continue
                if key in configured and self.normal_grid.item(r,2):
                    cell=self.normal_grid.item(r,2);cell.setToolTip('블록타임 '+configured[key]+' · 점심·수업일 경계 제외');cell.setBackground(QColor('#dceef8'))
        finally:self.normal_grid.blockSignals(previous)
    def _guided_normal(self):
        super()._guided_normal();self.pages[2].insertWidget(2,btn('블록타임 설정 · 2+1 / 2+2',lambda:self.guarded(lambda:self.edit_block_time(0))))
    def _guided_moving(self):
        super()._guided_moving();self.pages[3].insertWidget(2,btn('블록타임 설정 · 2+1 / 2+2',lambda:self.guarded(lambda:self.edit_block_time(1))))
    def edit_block_time(self,tab=0):
        self.ensure_idle();self.stash();dialog=BlockTimeDialog(self,tab)
        if not dialog.exec():return
        before=block_config(self.legacy.table)
        if before==dialog.cfg:return
        proposed=dialog.proposed;proposed['moves_dirty']=True;proposed['assignment_needs_seed']=True
        invalidate_structural_result(proposed,'블록타임 운영 형태를 변경했습니다. 다시 편성하세요.')
        self.annual['terms'][str(self.semester)]=proposed;write_json_sheet(self.legacy.table,BLOCK_TIME_SHEET,dialog.cfg)
        meta=read_json_sheet(self.legacy.table,'연간이동구조',{});meta.setdefault('occurrences',[]);meta['grade_periods']=proposed['grade_periods'];write_json_sheet(self.legacy.table,'연간이동구조',meta)
        encode_books(proposed,self.legacy.table,self.legacy.subjects);self.mark();self.status.setText('블록타임 설정을 적용했습니다. 기존 고정 교시와 충돌하면 필요한 칸의 고정을 풀고 다시 편성하세요.');self.fill_normal();self.fill_moves()



# 선택형 공통 벌점·이동 후보 선별. 이 파일은 배포용 단일 소스 안에 포함된다.
POLICY_SHEET = '선택형편성설정'
POLICY_VERSION = 'common-2'
POLICY_MODES = {'sum': '전체 부담 최소', 'balance': '균형 중시', 'worst': '최악 부담 우선', 'compare': '세 모드 순차 비교'}
POLICY_DEFAULTS = dict(schema=1, version=POLICY_VERSION, mode='balance', search='screen',
    candidates=6, trial_seconds=90, finalists=2, extend_seconds=180, final_seconds=600,
    total_seconds=1800, budget_mode='total', balance='top', top_percent=10, top_weight=1,
    anchor=500, exchange_weight=20, exchange=True, compare_scope='same', retry_unknown=1,
    adoption='policy', adoption_note='', seed=2027)


def actual_fixed_work(E,teacher,slot,busy):
    return bool(busy[teacher,slot]) and any(d.get('source') in ('반별 이동수업','이동수업 전체 교사','회의') for d in E.TEACHER_FIXED_DETAILS.get((teacher,slot),[]))


def available_slots(E,teacher,slot_infos,possible=None,busy=None):
    result=[]
    for i in slot_infos:
        s=i['slot_id'];work=bool(busy is not None and actual_fixed_work(E,teacher,s,busy))
        if E.childcare_blocked(teacher,s):continue
        if busy is not None and busy[teacher,s] and not work:continue
        if possible is None or possible.get((teacher,s)) or work:result.append(i)
    return result


def opportunity_limit(E,teacher,period,by_teacher,busy,slot_infos,possible=None):
    if teacher not in E.Y_MOVE_TEACHERS:return 2
    available=available_slots(E,teacher,slot_infos,possible,busy)
    load=len(by_teacher.get(teacher,[]))+sum(actual_fixed_work(E,teacher,i['slot_id'],busy) for i in slot_infos)
    return max(2,math.ceil(load*sum(i['period']==period for i in available)/max(1,len(available))))


_policy_original_annual=apply_annual_objective
def apply_annual_objective(E,model,x,teachers,by_teacher,slot_to_puzzles,slots,busy,penalties,add):
    work=defaultdict(bool,{(t,s):actual_fixed_work(E,t,s,busy) for (t,s),value in busy.items() if value})
    return _policy_original_annual(E,model,x,teachers,by_teacher,slot_to_puzzles,slots,work,penalties,add)


def policy_config(book=None, values=None):
    cfg = dict(POLICY_DEFAULTS)
    if book is not None: cfg.update(read_json_sheet(book, POLICY_SHEET, {}))
    if values: cfg.update(values)
    for key, choices in dict(mode=POLICY_MODES, search=('screen', 'staged'), budget_mode=('total', 'per_mode'),
                             balance=('top', 'hinge'), compare_scope=('same', 'pool'), adoption=('policy', 'severe')).items():
        if cfg[key] not in choices: raise ValueError('선택형 편성 설정 오류: '+key)
    for key, lo, hi in [('candidates',1,12),('trial_seconds',1,3600),('finalists',1,5),
                       ('extend_seconds',0,7200),('final_seconds',0,14400),('total_seconds',1,86400),
                       ('top_percent',1,100),('top_weight',1,20),('anchor',1,1000000),
                       ('exchange_weight',0,10000),('retry_unknown',0,3),('seed',0,2147480000)]:
        cfg[key] = integer(cfg[key], key, lo, hi)
    cfg['exchange'] = bool(cfg['exchange'])
    cfg['finalists'] = min(cfg['finalists'],cfg['candidates'])
    cfg['version'] = POLICY_VERSION
    return cfg


def upgrade_policy_core(source):
    """기존 필수 조건은 보존하고 확인된 채점·출력 연결 오류만 교정한다."""
    def patch(old,new):
        nonlocal source
        if source.count(old) != 1: raise RuntimeError('공통 벌점 엔진 연결점 불일치: '+old[:75])
        source=source.replace(old,new,1)
    patch('        pa=4, pb=5,','        pa=int(SCHOOL_SETTINGS.get("lunch_after",4)), pb=int(SCHOOL_SETTINGS.get("lunch_after",4))+1,')
    patch('                if need and size == need:',
          '                if need == 0:\n                    determined_teachers.add(t)\n                if need and size == need:')
    patch('        return bool(teacher_fixed_busy[(teacher_name, slot_id)])',
          '        return bool(teacher_fixed_busy[(teacher_name, slot_id)]) and any(d.get("source") in ("반별 이동수업","이동수업 전체 교사","회의") for d in TEACHER_FIXED_DETAILS.get((teacher_name,slot_id),[]))')
    # 점심은 실제 연속 근무 구간의 경계다. 점심 앞뒤 두 교시 동시 근무는 별도 항목이다.
    patch('                if len(slot_ids) < 3:\n                    continue',
          '                if len(slot_ids) < 3 or min(window_ps) <= W["pa"] < max(window_ps):\n                    continue')
    patch('                if len(slot_ids) < 4:\n                    continue',
          '                if len(slot_ids) < 4 or min(window_ps) <= W["pa"] < max(window_ps):\n                    continue')
    patch('            if None not in run3 and all(s in busy for s in run3):',
          '            if not start <= W["pa"] < start+2 and None not in run3 and all(s in busy for s in run3):')
    patch('            if None not in run4 and all(s in busy for s in run4):',
          '            if not start <= W["pa"] < start+3 and None not in run4 and all(s in busy for s in run4):')
    patch('    for rule_index, rule in enumerate(FACILITY_RULES):\n        if rule.get("max") is None and not rule.get("avoid"):\n            continue  # 대강 확보만 지정한 규칙: 동시수업 제약 없음',
          '    for rule_index, rule in enumerate(FACILITY_RULES if move_plan else []):\n        if rule.get("max") is None and not rule.get("avoid"):\n            continue  # 대강 확보만 지정한 규칙: 동시수업 제약 없음')
    patch('    W_DAEGANG = 5',
          '    if not move_plan:\n        add_unified_facility_terms(E,model,x,puzzles,slot_infos,add_global_penalty)\n\n    W_DAEGANG = 5')
    patch('tier_values = [tier_extra[k] * sum(solved_value(v) for v in tier_excess[k].values()) / 100 for k in range(len(tier_excess))]',
          'tier_values = [tier_extra[k] * sum(solved_value(v) for t,v in tier_excess[k].items() if t not in relief_set) / 100 for k in range(len(tier_excess))]')
    patch('(penalty_analysis.get("y_base_penalty_percent", Y_BASE_PENALTY_PERCENT) / 100) if is_y else 1.0,',
          '(relief_pct / 100) if t in relief_set else (penalty_analysis.get("y_base_penalty_percent", Y_BASE_PENALTY_PERCENT) / 100) if is_y else 1.0,')
    # 안내는 실제 반영 값에 맞춘다. 새 체계에서는 별도 공통 분해표를 작성한다.
    source=source.replace('Y 교사 기본패널티 10% 감면','육아시간 교사 기본 패널티 조정')
    source=source.replace('Y 교사 기본 패널티 90%, 공정성 15%, 상한 125%','육아시간 보호: 가능 교시 보정, 일괄 감면 없음')
    source=source.replace('공정성 기준 m은 첫 해의 중앙값','공정성 기준 m은 편성 기준의 고정값')
    patch("idx=rows[0].index('공정성 계산 기준 패널티');values=[r[idx] for r in rows[1:] if isinstance(r[idx],(int,float))]",
          "idx=rows[0].index('공통 조정 부담' if '공통 조정 부담' in rows[0] else '공정성 계산 기준 패널티');values=[r[idx] for r in rows[1:] if isinstance(r[idx],(int,float))]")
    source=source.replace('교사 공정성 기준 벌점: 평균','교사 조정 부담: 평균')
    source=source.replace("(BLOCK_SHEET,LOCK_SHEET,'블록타임설정','연간이동구조')","(BLOCK_SHEET,LOCK_SHEET,'블록타임설정','연간이동구조','배치금지')")
    source=source.replace('고정 배치표 칸에 교사 이름을 적어 둔 금지는 그 칸이 비어 있던 경우에만 옮겨집니다.','직접 입력한 교사명 금지도 결과의 배치금지 규칙으로 보존합니다.')
    patch('        self.guarded(run)\n    def open_result(self):',
          '        return self.guarded(run)\n    def open_result(self):')
    patch("    p.add_argument('--start-from',help='출발점으로 쓸 기존 시간표(결과 파일 등, 반시간표 시트)')",
          "    p.add_argument('--start-from',help='출발점으로 쓸 기존 시간표(결과 파일 등, 반시간표 시트)')\n    p.add_argument('--policy-mode',choices=['sum','balance','worst','compare'])\n    p.add_argument('--search-strategy',choices=['screen','staged'])\n    p.add_argument('--budget-seconds',type=int)\n    p.add_argument('--candidate-seconds',type=int)\n    p.add_argument('--candidate-count',type=int)")
    return source


def add_unified_facility_terms(E,model,x,puzzles,slots,add_global):
    """이동 분반·일반 반을 같은 점유 단위로 계산. 고정-only 공유도 누락하지 않는다."""
    for n,rule in enumerate(E.FACILITY_RULES):
        groups=defaultdict(list)
        for p in puzzles:
            if E.facility_match_puzzle(rule,p): groups[p['grade'],p['class']].append(p['id'])
        by_slot=defaultdict(list); by_class=defaultdict(dict); hours={}
        for key,pids in groups.items():
            hours[key]=len(pids)
            for info in slots:
                s=info['slot_id']; vs=[x[pid,s] for pid in pids if (pid,s) in x]
                if vs:
                    v=model.NewBoolVar(f'uf_{n}_{key}_{s}');model.Add(v==sum(vs))
                    by_slot[s].append(v);by_class[key][s]=v
        detail=E.FACILITY_FIXED_DETAIL[n] if n<len(getattr(E,'FACILITY_FIXED_DETAIL',[])) else {}
        fixed=E.FACILITY_FIXED[n] if n<len(E.FACILITY_FIXED) else {}
        fixed_classes=defaultdict(set)
        for s,count in fixed.items():
            labels=list(detail.get(s,[]))
            for i in range(int(count)):
                label=labels[i].split(' · ')[0] if i<len(labels) else f'점유미상_{s}_{i}'
                key=('moving',label)
                fixed_classes[key].add(s)
        for key,ss in fixed_classes.items():
            hours[key]=len(ss)
            for s in ss:by_class[key][s]=1;by_slot[s].append(1)
        overlaps={}
        for info in slots:
            s=info['slot_id'];vs=by_slot.get(s,[])
            if rule.get('max') is not None:model.Add(sum(vs)<=int(rule['max']))
            if rule.get('avoid') and len(vs)>=2:
                v=model.NewBoolVar(f'uf_overlap_{n}_{s}')
                model.Add(sum(vs)>=2).OnlyEnforceIf(v);model.Add(sum(vs)<=1).OnlyEnforceIf(v.Not());overlaps[s]=v
        if not rule.get('avoid'):continue
        for key,occ in by_class.items():
            shared=[]
            for s,v in occ.items():
                if s not in overlaps:continue
                if isinstance(v,int):shared.append(overlaps[s])
                else:
                    z=model.NewBoolVar(f'uf_share_{n}_{key}_{s}')
                    model.Add(z<=v);model.Add(z<=overlaps[s]);model.Add(z>=v+overlaps[s]-1);shared.append(z)
            if not shared:continue
            add_global(E.PE_SHARED_CLASS_HOUR_PENALTY*sum(shared),rule['name']+' 약한 동시수업')
            if hours[key]>=2:
                z=model.NewBoolVar(f'uf_all_{n}_{key}')
                model.Add(sum(shared)==hours[key]).OnlyEnforceIf(z)
                model.Add(sum(shared)<=hours[key]-1).OnlyEnforceIf(z.Not())
                add_global(E.PE_ALL_SHARED_CLASS_PENALTY*z,rule['name']+' 전체 동시수업')


def policy_monotone_bound(E,t,certain,slots,bt,busy,x):
    """고정된 칸을 더 채워도 줄지 않는 항목만 같은 식으로 계산한 보수적 하한."""
    W=E.teacher_weight_table(1);at={(i['day'],i['period']):i['slot_id'] for i in slots};info={i['slot_id']:i for i in slots}
    possible=defaultdict(list)
    for pid,s in x:
        if pid in bt.get(t,[]):possible[t,s].append(pid)
    result={};counts=Counter(info[s]['period'] for s in certain)
    ca,cb=counts[W['pa']],counts[W['pb']]
    la=opportunity_limit(E,t,W['pa'],bt,busy,slots,possible);lb=opportunity_limit(E,t,W['pb'],bt,busy,slots,possible)
    result['4교시 과다']=E.tier_total(W['over'],ca-la);result['5교시 과다']=E.tier_total(W['over'],cb-lb)
    result['1교시 과다']=max((v for k,v in W['first'].items() if counts[1]>=k),default=0)
    daily=Counter(info[s]['day'] for s in certain);day_slots=Counter(i['day'] for i in slots)
    result['요일 5개 이상']=W['day5']*sum(daily[d]>=E.day_limit(day_slots[d]) for d in day_slots)
    consec=False;score=0
    for day in DAYS:
        for start in range(1,13):
            for length,weight in ((3,W['w3']),(4,W['w4'])):
                if start<=W['pa']<start+length-1:continue
                if all(at.get((day,start+k)) in certain for k in range(length)):score+=weight;consec=True
    result['3·4연강']=score
    doubles=sum(at.get((day,W['pa'])) in certain and at.get((day,W['pb'])) in certain for day in DAYS)
    result['4·5교시 연강']=E.tier_total(W['double45'],doubles)
    types=int(E.level_on('t_over45') and ca>la)+int(E.level_on('t_over45') and cb>lb)+int(E.level_on('t_consec') and consec)+int(E.level_on('t_double45') and doubles>0)
    result['다중 위반 가중']=W['multi'][types]
    return result


def common_policy_model(E,puzzles,bc,bt,candidates,slots,busy,cfg):
    """필수 조건과 항목별 공통 원점수를 재사용하고 자동 교사 유형 배율은 제거한다."""
    saved=(E.MODEL_BUILD_ONLY if hasattr(E,'MODEL_BUILD_ONLY') else False,
           E.MOVE_MODEL_ONLY if hasattr(E,'MOVE_MODEL_ONLY') else False,dict(E.CRITERIA))
    annual_context=getattr(E,'ANNUAL_CONTEXT',{})
    try:
        E.MODEL_BUILD_ONLY=True;E.MOVE_MODEL_ONLY=False
        E.CRITERIA=dict(E.CRITERIA,free_teacher='off',fairness='off')
        E.ANNUAL_CONTEXT=dict(annual_context,history={t:(dict(v,score=0) if v.get('policy_version')!=POLICY_VERSION else v) for t,v in annual_context.get('history',{}).items()})
        model,x,meta=E.build_and_solve_model(puzzles,bc,bt,candidates,slots,busy)
    finally:E.MODEL_BUILD_ONLY,E.MOVE_MODEL_ONLY,E.CRITERIA=saved;E.ANNUAL_CONTEXT=annual_context
    model.ClearObjective();model.ClearHints()
    def iv(expr,name,lo=0,hi=1000000000):
        v=model.NewIntVar(lo,hi,name);model.Add(v==expr);return v
    raw=meta['teacher_original_penalty_vars'];cost={};credits={};targets={};recognized={};protected={}
    lower={};certain_by_teacher=defaultdict(set);info={a['slot_id']:a for a in slots}
    for (t,s),v in busy.items():
        if v and actual_fixed_work(E,t,s,busy):certain_by_teacher[t].add(s)
    for fx in E.FIXED_SUBJECT_CELLS:
        owners={p['teacher'] for p in puzzles if p['grade']==fx['grade'] and p['class']==fx['cls'] and p['subject']==fx['subject'] and (not fx['teacher'] or p['teacher']==fx['teacher'])}
        if len(owners)==1:certain_by_teacher[next(iter(owners))].add(fx['slot'])
    for t,ss in meta.get('forced_slots',{}).items():certain_by_teacher[t].update(ss)
    # 육아시간만 복원한 후보에서 실제로 보호되는 배치 기회를 센다.
    oldcare=E.CHILDCARE_SLOTS
    try:
        E.CHILDCARE_SLOTS=defaultdict(set)
        d=getattr(E,'BLOCK_DATA',None)
        potential=E.build_input_puzzles(d)[3] if d else candidates
    finally:E.CHILDCARE_SLOTS=oldcare
    W=E.teacher_weight_table(1);extra_global=defaultdict(list)
    for t in meta['teachers']:
        cats=meta['teacher_penalty_breakdown'].get(t,{})
        breakdown={k:iv(sum(vs),'pcat_'+str(i)+'_'+t) for i,(k,vs) in enumerate(cats.items())}
        meta.setdefault('policy_categories',{})[t]=breakdown
        reference=getattr(E,'POLICY_REFERENCE',None)
        if reference is not None:
            lb_cats=reference['categories'].get(t,{})
            lb=sum(lb_cats.values());determined=t in reference['determined']
            certain_by_teacher[t]=set(reference['certain'].get(t,[]))
        else:
            lb_cats=policy_monotone_bound(E,t,certain_by_teacher[t],slots,bt,busy,x)
            lb=sum(lb_cats.values());determined=t in meta.get('determined_teachers',set())
        lower[t]=raw[t] if determined else lb
        remain=model.NewIntVar(0,1000000000,'remaining_'+t)
        model.AddMaxEquality(remain,[raw[t]-lower[t],0])
        teacher_pids=set(bt.get(t,[]));poss={s for pid in teacher_pids for s in potential.get(pid,[]) if not busy[t,s]}
        protected[t]=len(set(oldcare.get(t,set())) & poss)
        grade1=meta.get('grade1_hours_by_teacher',{}).get(t,0)
        levelmap={'3·4연강':'t_consec','4교시 과다':'t_over45','4·5교시 연강':'t_double45'}
        flags=[];base=[W['w3'],W['over'][0],W['double45'][0]]
        ss=certain_by_teacher[t]
        fixed_run=sum(1 for day in DAYS for p in range(1,6) if not p<=W['pa']<p+2 and all(any(info[s]['day']==day and info[s]['period']==p+k for s in ss) for k in range(3)))
        fixed_pa=sum(info[s]['period']==W['pa'] for s in ss)
        fixed_double=sum(any(info[s]['day']==day and info[s]['period']==W['pa'] for s in ss) and any(info[s]['day']==day and info[s]['period']==W['pb'] for s in ss) for day in DAYS)
        fixed_costs=[lb_cats.get('3·4연강',0),lb_cats.get('4교시 과다',0),lb_cats.get('4·5교시 연강',0)]
        for i,cat in enumerate(levelmap):
            if E.level_on(levelmap[cat]) and base[i]>0 and cat in breakdown:
                available=model.NewIntVar(0,1000000000,f'ex_available_{i}_{t}')
                model.AddMaxEquality(available,[breakdown[cat]-fixed_costs[i],0])
                flag=model.NewBoolVar(f'ex_flag_{i}_{t}')
                model.Add(available>=base[i]).OnlyEnforceIf(flag);model.Add(available<base[i]).OnlyEnforceIf(flag.Not())
                flags.append((flag,base[i]))
        target=(3 if grade1>=12 else 2 if grade1>=8 else 0) if cfg['exchange'] and protected[t]>=3 and not determined else 0
        target=min(target,len(flags));targets[t]=target
        chosen=[];used=0
        for i,(flag,points) in enumerate(flags):
            z=model.NewBoolVar(f'ex_recognized_{i}_{t}')
            if not target:model.Add(z==0)
            else:
                under=model.NewBoolVar(f'ex_under_{i}_{t}')
                model.Add(used<target).OnlyEnforceIf(under);model.Add(used>=target).OnlyEnforceIf(under.Not())
                model.Add(z<=flag);model.Add(z<=under);model.Add(z>=flag+under-1)
            chosen.append(z*points);used=used+z
        count=iv(used,'recognized_count_'+t,hi=3);recognized[t]=count
        credit=model.NewIntVar(0,1000000000,'exchange_credit_'+t)
        model.AddMinEquality(credit,[sum(chosen),remain]);credits[t]=credit
        cost[t]=iv(remain-credit,'common_cost_'+t)
        short=model.NewIntVar(0,3,'exchange_short_'+t);model.AddMaxEquality(short,[target-count,0])
        extra_global['보호 시간 약한 교환 미달'].append(cfg['exchange_weight']*short)
    globals_used={k:list(v) for k,v in meta['global_penalty_breakdown'].items() if k!='1학년 부담분담 미달'}
    for k,v in extra_global.items():globals_used[k]=v
    global_expr=sum(e for vs in globals_used.values() for e in vs)
    total=iv(sum(cost.values())+global_expr,'policy_total',lo=-1000000000,hi=100000000000)
    worst=model.NewIntVar(0,1000000000,'policy_worst')
    model.AddMaxEquality(worst,list(cost.values()) or [0])
    k=max(1,math.ceil(len(cost)*cfg['top_percent']/100));threshold=model.NewIntVar(0,1000000000,'policy_top_threshold')
    tails=[]
    for t,v in cost.items():
        z=model.NewIntVar(0,1000000000,'policy_top_tail_'+t);model.AddMaxEquality(z,[v-threshold,0]);tails.append(z)
    # 최소화하면 상위 k명의 합이다. 출력 값은 실제 개인 비용에서 독립적으로 재계산한다.
    top=k*threshold+sum(tails);hinges=[]
    for t,v in cost.items():
        for i,(factor,weight) in enumerate(zip((1,2,4),(1,2,4))):
            z=model.NewIntVar(0,1000000000,f'policy_hinge_{i}_{t}');model.AddMaxEquality(z,[v-cfg['anchor']*factor,0]);hinges.append(weight*z)
    balance=total+(cfg['top_weight']*top if cfg['balance']=='top' else sum(hinges))
    meta.update(policy_version=POLICY_VERSION,policy_cost=cost,policy_credit=credits,policy_target=targets,
                policy_recognized=recognized,policy_protected=protected,policy_lower=lower,policy_globals=globals_used,
                policy_total=total,policy_worst=worst,policy_balance=balance,policy_top_k=k,policy_config=cfg,
                objective_scale=1,policy_certain=certain_by_teacher,policy_W=W,policy_busy=dict(busy),policy_bt=dict(bt))
    return model,x,meta


class PolicySolution:
    """목적 없는 첫 해도 실제 목적값으로 출력하고 증명 범위를 구분한다."""
    def __init__(self,solver,value,bound=None):self.solver=solver;self.value=value;self.bound=bound
    def Value(self,expr):return self.solver.Value(expr)
    def ObjectiveValue(self):return self.value
    def BestObjectiveBound(self):return self.bound if self.bound is not None else 0
    def StatusName(self,status=None):return self.solver.StatusName(status) if status is not None else self.solver.StatusName()
    def WallTime(self):return self.solver.WallTime()


def policy_metrics(E,meta,solver,puzzles,x,slots):
    value=lambda expr:int(solver.Value(expr))
    costs={t:value(v) for t,v in meta['policy_cost'].items()};raw={t:value(v) for t,v in meta['teacher_original_penalty_vars'].items()}
    globals_={k:sum(value(e) for e in vs) for k,vs in meta['policy_globals'].items()}
    top=sum(sorted(costs.values(),reverse=True)[:meta['policy_top_k']]);total=sum(costs.values())+sum(globals_.values())
    if value(meta['policy_total'])!=total:raise RuntimeError('공통 목적값 합계가 모델과 다릅니다.')
    hinges=sum(max(0,c-meta['policy_config']['anchor']*f)*w for c in costs.values() for f,w in zip((1,2,4),(1,2,4)))
    balance=total+(meta['policy_config']['top_weight']*top if meta['policy_config']['balance']=='top' else hinges)
    at={a['slot_id']:(a['day'],a['period']) for a in slots};occupied=defaultdict(set)
    for (t,s),details in E.TEACHER_FIXED_DETAILS.items():
        if any(d.get('source') in ('반별 이동수업','이동수업 전체 교사','회의') for d in details):occupied[t].add(at[s])
    bypid={p['id']:p for p in puzzles}
    for (pid,s),var in x.items():
        if pid in bypid and value(var):occupied[bypid[pid]['teacher']].add(at[s])
    severe=0;maxrun=0;day6=0;per_teacher={};L=meta['policy_W']['pa']
    for t in raw:
        runs=[];daily=[]
        for day in DAYS:
            ps=sorted(p for d,p in occupied[t] if d==day);daily.append(len(ps));run=0;prev=-2
            for p in ps:
                if p!=prev+1 or prev==L:
                    if run:runs.append(run)
                    run=1
                else:run+=1
                prev=p
            if run:runs.append(run)
        rmax=max(runs,default=0);n4=sum(r>=4 for r in runs);n6=sum(n>=6 for n in daily)
        maxrun=max(maxrun,rmax);severe+=n4;day6+=n6
        per_teacher[t]=dict(raw=raw[t],lower=value(meta['policy_lower'][t]),credit=value(meta['policy_credit'][t]),cost=costs[t],
            target=meta['policy_target'][t],recognized=value(meta['policy_recognized'][t]),protected=meta['policy_protected'][t],
            max_run=rmax,run4=n4,day6=n6,daily=daily,categories={k:value(e) for k,e in meta['policy_categories'][t].items()})
        expected=policy_recalculate_teacher(E,t,occupied[t],slots,meta,x)
        if expected!=raw[t]:raise RuntimeError(f'{t}: 공통 벌점 독립 대조 실패 (모델 {raw[t]}, 재계산 {expected})')
        r=per_teacher[t]
        if not 0<=r['lower']<=r['raw'] or r['raw']-r['lower']-r['credit']!=r['cost']:
            raise RuntimeError(t+': 불가피 부담·교환 몫 차감 합계가 맞지 않습니다.')
    return dict(total=total,raw_total=sum(raw.values()),max_cost=max(costs.values(),default=0),top_sum=top,top_k=meta['policy_top_k'],
                balance=balance,run4=severe,max_run=maxrun,day6=day6,globals=globals_,teachers=per_teacher)


def policy_recalculate_teacher(E,t,occupied,slots,meta,x):
    """배치 결과만으로 원점수를 다시 계산한다. 보조 변수 값과 독립적으로 저장을 검사한다."""
    W=meta['policy_W'];ps=Counter(p for d,p in occupied);byday=Counter(d for d,p in occupied)
    possible=defaultdict(list)
    for pid,s in x:
        if pid in meta['policy_bt'].get(t,[]):possible[t,s].append(pid)
    busy=defaultdict(bool,meta['policy_busy'])
    la=opportunity_limit(E,t,W['pa'],meta['policy_bt'],busy,slots,possible);lb=opportunity_limit(E,t,W['pb'],meta['policy_bt'],busy,slots,possible)
    score=E.tier_total(W['over'],ps[W['pa']]-la)+E.tier_total(W['over'],ps[W['pb']]-lb)
    score+=max((v for n,v in W['first'].items() if ps[1]>=n),default=0)
    day_slots=Counter(a['day'] for a in slots);weekly=len(occupied)
    low=W['daylow_low'] if weekly<=12 else W['daylow_normal']
    for day,n in day_slots.items():
        count=byday[day];score+=W['day5']*int(count>=E.day_limit(n))
        if weekly:score+=low.get(count,0)
    consec=False
    for day in day_slots:
        for start in range(1,13):
            for length,weight in ((3,W['w3']),(4,W['w4'])):
                if start<=W['pa']<start+length-1:continue
                if all((day,start+k) in occupied for k in range(length)):score+=weight;consec=True
    doubles=sum((day,W['pa']) in occupied and (day,W['pb']) in occupied for day in day_slots)
    score+=E.tier_total(W['double45'],doubles)
    types=int(E.level_on('t_over45') and ps[W['pa']]>la)+int(E.level_on('t_over45') and ps[W['pb']]>lb)+int(E.level_on('t_consec') and consec)+int(E.level_on('t_double45') and doubles>0)
    score+=W['multi'][types]
    return score


def policy_rank(metrics,mode,cfg):
    key=(metrics['max_cost'],metrics['total']) if mode=='worst' else (metrics['balance'] if mode=='balance' else metrics['total'],)
    return ((metrics['run4'],metrics['day6'])+key) if cfg['adoption']=='severe' else key


def optimize_policy(E,model,x,meta,puzzles,slots,seconds,mode,seed,stop,initial=None,on_seed=None):
    """모든 호출이 후보별 시간을 공유하고, 최대 부담 상한을 지키며 합계를 개선한다."""
    started=time.monotonic();deadline=started+max(0,seconds);records=[];best=None;last_gain=None
    expr=meta['policy_worst'] if mode=='worst' else meta['policy_balance'] if mode=='balance' else meta['policy_total']
    def hint(assignment):
        model.ClearHints()
        for key,var in x.items():
            if key in assignment:model.AddHint(var,int(assignment[key]))
    if initial:hint(initial)
    def run(name,quota,objective=None):
        nonlocal best,last_gain
        left=min(float(quota),deadline-time.monotonic())
        if left<=0.02 or stop():return None
        if objective is None:model.ClearObjective()
        else:model.Minimize(objective)
        sv=cp.CpSolver();sv.parameters.max_time_in_seconds=left;sv.parameters.num_search_workers=1 if objective is None else max(1,int(E.SEARCH_WORKERS))
        sv.parameters.random_seed=seed+len(records)*101;sv.parameters.randomize_search=True;sv.parameters.linearization_level=0
        if name=='첫 완성 해' and initial:
            hinted={pid for (pid,s),v in initial.items() if v and (pid,s) in x}
            sv.parameters.fix_variables_to_their_hinted_value=all(p['id'] in hinted for p in puzzles)
        stage_gain=None;stage_ref=None;last_emit=0
        class Watch(cp.CpSolverSolutionCallback):
            def on_solution_callback(self):
                nonlocal stage_gain,stage_ref,last_emit
                if stop():self.StopSearch()
                now=time.monotonic()
                score=self.ObjectiveValue() if objective is not None else 0
                if stage_ref is None or score<stage_ref:
                    stage_ref=score;stage_gain=now-started
                if now-last_emit>=0.5:
                    progress=getattr(E,'POLICY_PROGRESS',None)
                    if progress:progress(name,None)
                    else:E.emit_progress(0,name)
                    last_emit=now
        tick=time.monotonic();status=policy_solve_with_stop(sv,model,stop,Watch())
        elapsed=time.monotonic()-tick
        record=dict(stage=name,status=sv.StatusName(status),seconds=elapsed,seed=int(sv.parameters.random_seed),workers=int(sv.parameters.num_search_workers),bound=None,objective=None)
        if status in (cp.FEASIBLE,cp.OPTIMAL):
            metrics=policy_metrics(E,meta,sv,puzzles,x,slots);key=policy_rank(metrics,mode,dict(meta['policy_config'],adoption='policy'))
            actual=metrics['max_cost'] if mode=='worst' else metrics['balance'] if mode=='balance' else metrics['total']
            proof=(status==cp.OPTIMAL and objective is not None)
            record.update(objective=int(sv.Value(objective)) if objective is not None else actual,
                          bound=float(sv.BestObjectiveBound()) if objective is not None else None,optimal=proof)
            result=dict(solver=PolicySolution(sv,actual,record['bound'] if name!='전체 합 개선' else None),status=cp.FEASIBLE,
                        metrics=metrics,key=key,assignment={key:int(sv.Value(v)) for key,v in x.items()})
            if best is None or key<best['key']:
                best=result;last_gain=stage_gain if stage_gain is not None else time.monotonic()-started
                print(f'[벌점] {last_gain:.2f}|{actual:.3f}',flush=True)
            if mode!='worst' and proof:best['status']=cp.OPTIMAL
            hint(best['assignment'])
            print('[저장가능] 검증 가능한 완성 시간표를 확보했습니다. 전체 중단 시 보존합니다.',flush=True)
            if name=='첫 완성 해' and on_seed:on_seed(result['assignment'])
        records.append(record)
        return record
    first=min(float(E.FIRST_SOLUTION_SECONDS),max(0.1,seconds*0.4))
    run('첫 완성 해',first,None)
    # 완전 힌트가 새 제약에 맞지 않아도 남은 예산 안에서 일반 탐색을 진행한다.
    left=max(0,deadline-time.monotonic())
    if mode=='worst':
        phase=run('최대 개인 부담 개선',left*0.55,meta['policy_worst'])
        if best and not stop():
            cap=best['metrics']['max_cost'];model.Add(meta['policy_worst']<=cap)
            secondary=run('전체 합 개선',max(0,deadline-time.monotonic()),meta['policy_total'])
            if phase and secondary and phase.get('optimal') and secondary.get('optimal'):
                best['status']=cp.OPTIMAL;best['solver'].bound=phase['bound']
    elif not stop():run('공통 부담 개선',left,expr)
    if best:
        best.update(stages=records,seconds=time.monotonic()-started,last_improvement=last_gain,
                    end_reason='사용자 중단' if stop() else '최적성 증명' if best['status']==cp.OPTIMAL else '제한시간 종료',
                    completed_stage=records[-1]['stage'] if records else '첫 완성 해')
    return best,records


def policy_solve_with_stop(solver,model,requested,callback=None):
    if requested():return cp.UNKNOWN
    done=threading.Event()
    def monitor():
        while not done.wait(0.1):
            if requested():solver.StopSearch();return
    thread=threading.Thread(target=monitor,daemon=True);thread.start()
    try:return solver.Solve(model,callback)
    finally:done.set();thread.join(timeout=0.3)


def write_policy_candidate(E,d,puzzles,x,result,meta,cfg,folder,identity):
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=True);old=E.WORK_DIR;E.WORK_DIR=str(folder)
    try:
        E.verify_assignment(d,puzzles,x,result['solver'])
        path=E.write_result(d,result['status'],result['solver'],x,puzzles,dict(summary=[],input_issues=[],feasible=True),None)
    finally:E.WORK_DIR=old
    if not path:raise RuntimeError('완성 후보를 저장하지 못했습니다.')
    book=load_workbook(path);metrics=result['metrics']
    for name in ('교사패널티분석','목적함수분석','선택형실행정보','탐색단계','교시_균형기준'):
        if name in book:del book[name]
    ws=book.create_sheet('교사패널티분석')
    cats=sorted({k for row in metrics['teachers'].values() for k in row['categories']})
    ws.append(['교사','원래 교사 패널티','확인된 불가피 부담','인정 교환 부담','공통 조정 부담','유효 보호 기회','교환 목표','인정 교환 종류','교환 미달','최대 연속 수업','4연속 이상 구간','하루 6시간 이상 일수',*cats])
    for t,r in sorted(metrics['teachers'].items()):
        ws.append([t,r['raw'],r['lower'],r['credit'],r['cost'],r['protected'],r['target'],r['recognized'],max(0,r['target']-r['recognized']),r['max_run'],r['run4'],r['day6'],*[r['categories'].get(k,0) for k in cats]])
    ws=book.create_sheet('목적함수분석');ws.append(['항목','점수','설명'])
    ws.append(['교사 원점수 합',metrics['raw_total'],'유형별 연강 배율·시수별 공정성 배율 미적용'])
    ws.append(['확인된 불가피 부담 차감',-sum(r['lower'] for r in metrics['teachers'].values()),'일부 고정은 보수적 하한, 전부 정해진 교사는 실제 비용 전부'])
    ws.append(['인정 교환 부담 차감',-sum(r['credit'] for r in metrics['teachers'].values()),'실제 발생한 인정 항목만 상한 내 차감. 불가피분 중복 차감 없음'])
    for k,v in metrics['globals'].items():ws.append([k,v,'글로벌 비용'])
    mode=identity['mode'];extra=(metrics['balance']-metrics['total']) if mode=='balance' else 0
    ws.append(['균형 추가 비용',extra,'상위 부담 합 또는 공통 구간 규칙'])
    component_sum=metrics['raw_total']-sum(r['lower']+r['credit'] for r in metrics['teachers'].values())+sum(metrics['globals'].values())+extra
    if component_sum!=metrics['total']+extra:raise RuntimeError('출력 분해 합계와 공통 목적값이 다릅니다.')
    ws.append([])
    ws.append(['합계',component_sum,'최악 부담 우선의 후순위 합계는 전체 합. 1단계 목표는 아래 별도'])
    ws.append(['현재 목적값',metrics['max_cost'] if mode=='worst' else component_sum,'현재 모드의 1차 비교값. 다른 모드의 자체 목적값과 직접 비교하지 않음'])
    ws.append(['합계 검증', '통과' if component_sum==metrics['total']+extra else '오류','항목별 합계와 공통 채점 대조'])
    ws.append(['개인 부담 최댓값',metrics['max_cost'],'최악 부담 우선 1단계 목적'])
    ws.append(['상위 부담 인원',metrics['top_k'],'올림 적용'])
    ws.append(['상위 부담 합',metrics['top_sum'],'모든 모드의 공통 지표'])
    ws.append(['범위','현재 이동 배치를 고정한 일반수업 최적화','이동·일반 전체 조합의 전역 최적성 증명이 아님'])
    ws=book.create_sheet('선택형실행정보');ws.append(['항목','값'])
    metadata=dict(identity,policy_version=POLICY_VERSION,mode_name=POLICY_MODES[mode],policy=json.dumps(cfg,ensure_ascii=False),
                  seconds=round(result['seconds'],3),last_improvement=result['last_improvement'],end_reason=result['end_reason'],
                  completed_stage=result['completed_stage'],automatic_teacher_multiplier=False,explicit_relief='공통 체계에서는 교사별 할인 미적용',
                  lunch_after=meta['policy_W']['pa'],input_snapshot='비교실행.json의 원본 TABLE.xlsx·t2.xlsx',
                  optimal_scope='각 단계가 실제 최적성을 증명한 경우에만 해당 이동 고정·목적 범위에서 유효')
    for k,v in metadata.items():ws.append([k,str(v) if not isinstance(v,(int,float,bool)) else v])
    ws=book.create_sheet('탐색단계');ws.append(['단계','상태','실행 초','시드','목적값','증명된 하한','최적성 증명'])
    for r in result['stages']:ws.append([r['stage'],r['status'],r['seconds'],r['seed'],r.get('objective'),r.get('bound'),r.get('optimal',False)])
    ws=book.create_sheet('교시_균형기준');ws.append(['교사','주당 시수','가능 시간 수','1교시 기준','7교시 기준','4교시 기준','5교시 기준'])
    for t,r in E.EDGE_EXPECTED.items():ws.append([t,r['hours'],r['available']]+[round(r['expected'][str(p)],3) for p in (1,7,4,5)])
    write_json_sheet(book,POLICY_SHEET,cfg);write_json_sheet(book,'편성후보정보',identity)
    if '로그' in book:
        log_values={'교사 공정성 가중치':'같은 항목에는 공통 점수. 자동 유형 배율·교사별 할인 없음',
            'Y코드 교사 공정성':'공통 부담 집계. 보호 시간은 필수 조건으로 유지',
            'Y코드 기본 패널티':'일괄 감면 없음. 실제 인정 교환 몫만 별도 차감',
            'Y코드 과도 불이익 보호':'교사 유형별 별도 상한 대신 선택한 공통 부담 집계 적용',
            '교사 공정성(쏠림 방지)':POLICY_MODES[mode],
            '1학년 부담 분담':f'유효 보호 기회·켜진 항목 기준의 약한 교환, 미달 종류당 {cfg["exchange_weight"]}점',
            '1학년 부담 유형':'켜진 항목만 대상. 실제 추가 부담에 대해 인정 상한 적용',
            '조정 가능 0~1시수':'공통 기준 적용. 전부 정해진 교사의 비용은 별도 불가피 부담으로 표시',
            '고정-only 위반':'실제 부담에 표시하고 확인된 불가피 몫만 조정 부담에서 차감',
            '편성 기준':POLICY_VERSION+' · '+POLICY_MODES[mode]}
        for row in book['로그'].iter_rows():
            if row[0].value in log_values:row[1].value=log_values[row[0].value]
    write_movement_views(book,d['wb'])
    errors=write_class_credit_audit(book,d['wb'],load_workbook(E.T2_FILE))
    student_plan=read_json_sheet(d['wb'],'학생개별검증계획',{})
    audit=write_student_timetable_audit(book,student_plan,d['wb'],load_workbook(E.T2_FILE)) if student_plan else dict(issues=[])
    for name in ('교사패널티분석','목적함수분석','선택형실행정보','탐색단계','교시_균형기준'):E.style_sheet(book[name])
    book.save(path);book.close()
    if errors or audit['issues']:raise RuntimeError('후보의 학점·학생 검증 실패: '+str((errors+audit['issues'])[:5]))
    return str(path)


def policy_active_input(E,d,plan,placement,args):
    table=E.copy_book(d['wb'])
    if plan['units']:E.apply_move_placement(table,d,plan,placement)
    active=E.load_inputs(table,args.t2,E);pp,cc,tt,candidates=E.build_input_puzzles(active)
    bounds=read_json_sheet(table,'연간이동구조',{}).get('grade_periods',{})
    room_busy={(u['grade'],room,placement[u['id']]) for u in plan['units'] for room in u['rooms']} if plan['units'] else set()
    for p in pp:
        candidates[p['id']]=[s for s in candidates[p['id']] if (p['grade'],p['class'],s) not in room_busy and not E.childcare_blocked(p['teacher'],s) and not active['busy'][p['teacher'],s] and (not bounds or active['slots'][s]['period']<=bounds[str(p['grade'])][active['slots'][s]['day']])]
    return active,pp,cc,tt,candidates


def policy_start_placement(E,plan,slots,path=None):
    """기존 결과의 이동 위치를 읽되 담당·묶음·잠금 조건이 맞는 경우에만 후보로 사용한다."""
    if not path:return {u['id']:u['slot'] for u in plan['units'] if u['slot'] in u['allowed']}
    book=load_workbook(path,read_only=True,data_only=True)
    try:
        if '고정배치' not in book:return None
        rows=list(book['고정배치'].values);at={i['slot_id']:(i['day'],i['period']) for i in slots}
        cols={E.slot_key(v):c for c,v in enumerate(rows[0]) if E.slot_key(v)}
        classes={E.class_key(r[0]):r for r in rows[1:] if r and E.class_key(r[0])}
        placement={}
        for u in plan['units']:
            found=[]
            for s in u['allowed']:
                col=cols.get(at[s])
                if col is not None and all((u['grade'],c) in classes and col<len(classes[u['grade'],c]) and str(classes[u['grade'],c][col] or '').strip()==str(code) for c,code in u['cells'].items()):found.append(s)
            if len(found)!=1:return None
            placement[u['id']]=found[0]
        return placement
    finally:book.close()


def policy_input_digest(table,subjects):
    # 실제 조건 값을 비교해 후보 채택 시 입력이 바뀌었는지 확인한다.
    def rows(book):
        result={}
        for w in book:
            if w.title in (POLICY_SHEET,'연간참고','단계편성설정'):continue
            if w.title=='부분수정기준':
                partial=read_json_sheet(book,w.title,{})
                if partial.get('active'):result[w.title]={k:v for k,v in partial.items() if k!='source_result'}
                continue
            data=[]
            for row in w.values:
                values=[None if v=='' else v for v in row]
                while values and values[-1] is None:values.pop()
                data.append(values)
            while data and not data[-1]:data.pop()
            result[w.title]=data
        return result
    return stable_digest(dict(table=rows(table),subjects=rows(subjects)))


def policy_comparison_book(path,manifest):
    book=Workbook();ws=book.active;ws.title='후보비교'
    ws.append(['모드','이동 후보','단계','상태','전체 공통 부담','최대 개인 부담','상위 부담 합','4연속 이상','하루 6시간 이상','누적 탐색 초','최근 개선 초','종료 이유','모드 추천','결과 파일'])
    winners={r['id'] for r in manifest.get('winners',[])}
    for r in manifest['attempts']:
        m=r.get('metrics',{})
        ws.append([POLICY_MODES[r['mode']],r['candidate'],r['stage'],r['status'],m.get('total'),m.get('max_cost'),m.get('top_sum'),m.get('run4'),m.get('day6'),round(r.get('cumulative_seconds',r.get('seconds',0)),2),r.get('last_improvement'),r.get('end_reason'),r.get('id') in winners,r.get('path','')])
        if r.get('path'):
            ws.cell(ws.max_row,14).hyperlink=os.path.relpath(r['path'],Path(path).parent);ws.cell(ws.max_row,14).style='Hyperlink'
    info=book.create_sheet('실행조건');info.append(['항목','값'])
    for key in ('run_id','input_digest','started_at','elapsed_seconds','config','scope','adoption','stopped'):
        value=manifest.get(key);info.append([key,json.dumps(value,ensure_ascii=False) if isinstance(value,(dict,list)) else value])
    info.append(['채택','후보를 확인하고 프로그램의 이 결과 채택 버튼으로 선택합니다. 모드 자체 점수끼리 대소 비교하지 않습니다.'])
    if manifest.get('adopted'):info.append(['채택 기록',json.dumps(manifest['adopted'],ensure_ascii=False)])
    backend().style_sheet(ws);backend().style_sheet(info);book.save(path);book.close()


def policy_engine_main(args):
    E=backend()
    if args.check_only:return _policy_previous_engine(args)
    start=time.monotonic();root=Path(args.output or Path(args.table).parent).resolve();root.mkdir(parents=True,exist_ok=True)
    run_id=time.strftime('%Y%m%d_%H%M%S')+'_'+uid()[:8];out=root/('비교_'+run_id);out.mkdir()
    E.WORK_DIR=str(out);E.TABLE_FILE=args.table;E.T2_FILE=args.t2;E.STOP_FILE=args.stop_file;E.FAIRNESS_ANCHOR=None;E.INITIAL_ASSIGNMENT={};E.PROGRESS_SPAN=(0,100);E.PROGRESS_LAST=0;E.BATCH_RUN_COUNT=1;E.BATCH_RUN_INDEX=1
    E.ASK_RELIEF_FILE=None;E.SEARCH_WORKERS=1
    if getattr(args,'parent_pid',None):E.watch_parent(args.parent_pid);E.lower_engine_priority()
    d=E.load_inputs(args.table,args.t2,E);subjects=load_workbook(args.t2);overrides={}
    for arg,key in [('policy_mode','mode'),('search_strategy','search'),('budget_seconds','total_seconds'),('candidate_seconds','trial_seconds'),('candidate_count','candidates')]:
        if getattr(args,arg,None) is not None:overrides[key]=getattr(args,arg)
    cfg=policy_config(d['wb'],overrides)
    modes=['sum','balance','worst'] if cfg['mode']=='compare' else [cfg['mode']]
    total_budget=cfg['total_seconds']*(len(modes) if cfg['budget_mode']=='per_mode' else 1)
    deadline=start+total_budget
    E.POLICY_PROGRESS=lambda label,value=None:E.emit_progress(min(99,100*(time.monotonic()-start)/max(1,total_budget)),label,value)
    issues=E.fast_check(d)+compiled_wave_subject_issues(d['wb'])+class_credit_audit(d['wb'],subjects)['issues']
    for i in issues:print(f'[{i["level"]}] {i["category"]}: {i["detail"]}',flush=True)
    if any(i['level']=='치명적' for i in issues):print('[입력오류] 공통 입력 오류를 먼저 수정하세요.',flush=True);return 2
    puzzles,bc,bt,candidates=E.build_input_puzzles(d);plan=E.build_move_plan(d,[1,2,3],puzzles,candidates)
    if plan['fatal']:print('[입력오류] 이동 차수의 교사·잠금·가능 시간을 확인하세요.',flush=True);return 2
    E.POLICY_REFERENCE=build_policy_reference(E,d,puzzles,bt,candidates,plan)
    signature=lesson_signature(subjects,d['wb']);input_digest=policy_input_digest(d['wb'],subjects)
    E.copy_book(d['wb']).save(out/'TABLE.xlsx');subjects.save(out/'t2.xlsx')
    manifest=dict(schema=1,run_id=run_id,input_digest=input_digest,started_at=time.strftime('%Y-%m-%d %H:%M:%S'),config=cfg,
                  scope='동일 이동 배치에서 일반수업만 비교' if cfg['mode']=='compare' and cfg['compare_scope']=='same' else '공통 이동 후보 목록에서 비교',
                  adoption=cfg['adoption'],attempts=[],movement=[],winners=[],stopped=False,elapsed_seconds=0)
    manifest_path=out/'비교실행.json';next_file=Path(str(args.stop_file)+'.next') if args.stop_file else out/'다음후보요청'
    E.POLICY_RECOVERY=(manifest,manifest_path)
    next_file.unlink(missing_ok=True)
    next_mode=Path(str(args.stop_file)+'.nextmode') if args.stop_file else out/'다음모드요청';next_mode.unlink(missing_ok=True)
    def checkpoint():
        manifest['elapsed_seconds']=round(time.monotonic()-start,3);manifest['stopped']=E.stop_requested()
        write_json(manifest_path,manifest)
    requested=E.stop_requested
    def global_stop():return requested() or time.monotonic()>=deadline
    checkpoint();print('[비교파일] '+str(manifest_path),flush=True)
    count=1 if not plan['units'] or cfg['mode']=='compare' and cfg['compare_scope']=='same' else cfg['candidates'] if cfg['search']=='screen' else staged_config(d['wb'])['rounds']
    placements=[];pool=[];move_cfg=staged_config(d['wb']);move_cfg['seed']=cfg['seed']
    if plan['units']:
        origin=policy_start_placement(E,plan,d['slots'],getattr(args,'start_from',None))
        if origin is not None and len(origin)==len(plan['units']):
            placements.append(origin);pool.append(dict(id='M0',placement=origin,moving_mean=None,baseline=True))
    # 모드마다 같은 이동 후보를 제공한다. 부분 부하의 요일 저시수·자동 배율은 사용하지 않는다.
    for i in range(max(0,count-len(pool))):
        if global_stop():break
        if not plan['units']:pool.append(dict(id='M1',placement={},moving_mean=None));break
        E.load_inputs(d['wb'],args.t2,E);remaining=max(0,deadline-time.monotonic())
        if remaining<0.2:break
        current=dict(move_cfg,move_seconds=min(move_cfg['move_seconds'],max(1,remaining*0.15)),legacy_band=False)
        oldcrit=dict(E.CRITERIA)
        try:
            E.CRITERIA=dict(E.CRITERIA,free_teacher='off',t_daylow='off')
            E.stop_requested=lambda:global_stop() or next_file.exists()
            print(f'[단계편성] 이동 후보 {i+1}/{count} 생성 · 부분 부하 참고 점수',flush=True)
            candidate=solve_movement_candidate(d,plan,puzzles,current,None,placements,i)
        finally:E.CRITERIA=oldcrit;E.stop_requested=requested
        next_file.unlink(missing_ok=True)
        rec={k:v for k,v in candidate.items() if k!='placement'};rec['candidate']='M'+str(i+1);manifest['movement'].append(rec)
        if candidate['status'] not in ('FEASIBLE','OPTIMAL'):
            checkpoint()
            if candidate['status']=='INFEASIBLE':break
            continue
        placement=candidate['placement'];placements.append(placement)
        pool.append(dict(id=rec['candidate'],placement=placement,moving_mean=candidate['moving_mean']))
        checkpoint()
    if not pool:checkpoint();print('[편성실패] 이동 후보 미발견. UNKNOWN은 불가능 확정이 아닙니다.',flush=True);return 3
    # 서로 다른 이동 후보에는 별도의 첫 해 캐시. 앞 모드의 개선 결과를 다음 모드에 넘기지 않는다.
    shared_seed={};cumulative=defaultdict(float);best_for={};saved_by_id={}
    def evaluate(candidate,mode,quota,stage,previous=None):
        if global_stop() or quota<=0.05:return None
        next_file.unlink(missing_ok=True)
        identity=dict(run_id=run_id,id=uid()[:12],candidate=candidate['id'],mode=mode,stage=stage,input_digest=input_digest)
        active,pp,cc,tt,slots=policy_active_input(E,d,plan,candidate['placement'],args)
        if getattr(args,'workers',None):E.SEARCH_WORKERS=max(1,min(int(args.workers),os.cpu_count() or 1))
        if lesson_signature(subjects,active['wb'])!=signature:raise RuntimeError('후보 시험 중 교사·수강 분반·시수가 변경되었습니다.')
        cap_issues=normal_capacity_issues(active,pp,slots)
        if cap_issues:
            rec=dict(identity,status='INFEASIBLE',issues=cap_issues,seconds=0);manifest['attempts'].append(rec);checkpoint();return rec
        model,x,meta=common_policy_model(E,pp,cc,tt,slots,active['slots'],active['busy'],cfg)
        initial=None
        hint_path=previous.get('path') if previous else getattr(args,'start_from',None)
        if hint_path and Path(hint_path).is_file():initial=E.timetable_hint(hint_path,active,pp,slots)[0]
        if not initial or not previous and candidate['id'] in shared_seed:initial=shared_seed.get(candidate['id'])
        def seed_ready(assignment):
            if candidate['id'] not in shared_seed:shared_seed[candidate['id']]=dict(assignment)
        def stop():return global_stop() or next_file.exists() or next_mode.exists()
        quota=min(quota,max(0,min(deadline,mode_end)-time.monotonic()))
        print(f'[단계편성] {POLICY_MODES[mode]} · {candidate["id"]} · {stage} · 최대 {quota:.1f}초',flush=True)
        result,records=optimize_policy(E,model,x,meta,pp,active['slots'],quota,mode,cfg['seed'],stop,initial,seed_ready)
        used=sum(r['seconds'] for r in records);cumulative[mode,candidate['id']]+=used
        rec=dict(identity,status='FEASIBLE' if result else records[-1]['status'] if records else 'UNKNOWN',seconds=used,allocated_seconds=quota,cumulative_seconds=cumulative[mode,candidate['id']],stages=records,shared_start=candidate['id'] in shared_seed)
        if result:
            result['seconds']=used
            path=write_policy_candidate(E,active,pp,x,result,meta,cfg,out/identity['id'],identity)
            rec.update(path=path,metrics=result['metrics'],last_improvement=result['last_improvement'],end_reason=result['end_reason'],completed_stage=result['completed_stage'])
            # 후보를 연장한 결과가 나빠져도 저장한 최선 결과를 유지한다.
            key=(mode,candidate['id']);old=best_for.get(key)
            if not old or policy_rank(rec['metrics'],mode,cfg)<policy_rank(old['metrics'],mode,cfg):best_for[key]=rec
            saved_by_id[rec['id']]=rec
        manifest['attempts'].append(rec);checkpoint()
        if rec.get('path'):print('[결과파일] '+rec['path'],flush=True)
        return rec
    # 후보 생성 후 남은 시간을 모드별로 고정 배정한다. 남은 시간을 뒤 모드에 몰아주지 않는다.
    available=max(0,deadline-time.monotonic());per_mode=available/len(modes)
    for mi,mode in enumerate(modes):
        if global_stop():break
        next_mode.unlink(missing_ok=True)
        mode_end=min(deadline,time.monotonic()+per_mode)
        def left():return max(0,min(deadline,mode_end)-time.monotonic())
        # 후보 시험 시간을 같게 배정하고, 후속 개선 예산도 남긴다.
        reserve=0.5 if cfg['search']=='screen' and len(pool)>1 and (cfg['extend_seconds'] or cfg['final_seconds']) else 0
        trial=min(cfg['trial_seconds'],left()*(1-reserve)/len(pool)) if cfg['search']=='screen' else left()/len(pool)
        for candidate in pool:
            if left()<=0.05 or global_stop() or next_mode.exists():break
            rec=evaluate(candidate,mode,min(trial,left()),'짧은 시험' if cfg['search']=='screen' else '회차별 개선')
            if cfg['search']=='staged' and rec and not rec.get('path'):break
        unresolved=[c for c in pool if (mode,c['id']) not in best_for]
        for candidate in unresolved[:cfg['retry_unknown'] if cfg['search']=='screen' else 0]:
            recs=[r for r in manifest['attempts'] if r['mode']==mode and r['candidate']==candidate['id']]
            if recs and recs[-1]['status']=='UNKNOWN' and left()>0.1 and not next_mode.exists():evaluate(candidate,mode,min(cfg['trial_seconds'],left()*0.25),'미발견 후보 재시험')
        ranked=sorted((r for (md,cid),r in best_for.items() if md==mode),key=lambda r:policy_rank(r['metrics'],mode,cfg))
        finalists=ranked[:cfg['finalists']] if cfg['search']=='screen' else []
        extend_quota=min(cfg['extend_seconds'],left()*0.5/max(1,len(finalists)))
        for n,r in enumerate(finalists):
            candidate=next(c for c in pool if c['id']==r['candidate'])
            quota=min(extend_quota,left())
            if quota>0.05 and not global_stop() and not next_mode.exists():evaluate(candidate,mode,quota,'상위 후보 연장',r)
        ranked=sorted((r for (md,cid),r in best_for.items() if md==mode),key=lambda r:policy_rank(r['metrics'],mode,cfg))
        if cfg['search']=='screen' and ranked and left()>0.05 and cfg['final_seconds'] and not next_mode.exists():
            r=ranked[0];candidate=next(c for c in pool if c['id']==r['candidate'])
            evaluate(candidate,mode,min(cfg['final_seconds'],left()),'최종 집중 개선',r)
        ranked=sorted((r for (md,cid),r in best_for.items() if md==mode),key=lambda r:policy_rank(r['metrics'],mode,cfg))
        if ranked:manifest['winners'].append(ranked[0])
        checkpoint()
    # 전체 중단이 첫 모드 도중 발생해도 확보된 결과는 추천 목록에 넣어 반환한다.
    for mode in modes:
        if any(r['mode']==mode for r in manifest['winners']):continue
        ranked=sorted((r for (md,cid),r in best_for.items() if md==mode),key=lambda r:policy_rank(r['metrics'],mode,cfg))
        if ranked:manifest['winners'].append(ranked[0])
    checkpoint();comparison=out/'후보비교.xlsx';policy_comparison_book(comparison,manifest)
    print('[비교파일] '+str(manifest_path),flush=True);print('[비교엑셀] '+str(comparison),flush=True)
    for rec in manifest['winners']:print('[결과파일] '+rec['path'],flush=True)
    if not manifest['winners']:print('[편성실패] 전체 완성 해 미발견. 입력·실행 기록을 보존했습니다.',flush=True);return 3
    E.emit_progress(100,'중단 · 확보한 결과 저장 완료' if E.stop_requested() else '후보 비교 완료 · 채택할 시간표를 선택하세요.')
    return 0


_policy_engine_run=policy_engine_main
def policy_engine_main(args):
    """예외가 발생해도 이미 검증·저장한 완성 후보의 연결은 남긴다."""
    E=backend();E.POLICY_RECOVERY=None
    try:return _policy_engine_run(args)
    except Exception as error:
        recovery=getattr(E,'POLICY_RECOVERY',None)
        if recovery:
            manifest,path=recovery;cfg=manifest['config'];manifest['error']=f'{type(error).__name__}: {error}'
            winners=[]
            for mode in ('sum','balance','worst'):
                found=[r for r in manifest['attempts'] if r['mode']==mode and r.get('path') and Path(r['path']).is_file()]
                if found:winners.append(min(found,key=lambda r:policy_rank(r['metrics'],mode,cfg)))
            manifest['winners']=winners;write_json(path,manifest)
            try:policy_comparison_book(path.with_name('후보비교.xlsx'),manifest)
            except Exception:pass
            print('[비교파일] '+str(path),flush=True)
            for rec in winners:print('[결과파일] '+rec['path'],flush=True)
        print('[실행오류] '+str(error)+' · 이미 저장한 후보와 실행 기록은 보존했습니다.',flush=True)
        traceback.print_exc();return 4


_policy_base_backend=backend
_policy_previous_engine=None
def backend():
    global _policy_previous_engine
    E=_policy_base_backend()
    if getattr(E,'POLICY_INSTALLED',False):E.engine_main=policy_engine_main;return E
    E.POLICY_INSTALLED=True;E.add_unified_facility_terms=add_unified_facility_terms
    _policy_previous_engine=E.engine_main;E.engine_main=policy_engine_main
    E.PROGRAM_VERSION='4.0';E.PROGRAM_NAME='만두 시간표만들기 4.0';E.CREDIT=f'{E.PROGRAM_NAME} · 제작자 {E.AUTHOR}'
    E.App.criteria_dialog=common_criteria_dialog
    old_parts=E.score_parts
    def parts(book):
        if '선택형실행정보' not in book:return old_parts(book)
        items={}
        for row in list(book['목적함수분석'].values)[1:]:
            if not row[0]:break
            if isinstance(row[1],(int,float)):items[str(row[0])]=row[1]
        teacher=sum(items.get(k,0) for k in ('교사 원점수 합','확인된 불가피 부담 차감','인정 교환 부담 차감'))
        fair=items.get('균형 추가 비용',0);total=sum(items.values())
        return items,dict(teacher=teacher,fair=fair,school=total-teacher-fair,student=0,total=total)
    E.score_parts=parts
    def show_criteria(owner):
        c=owner.criteria()
        if hasattr(owner,'criteria_label'):owner.criteria_label.setText('공통 항목 기준 · '+', '.join(E.CRITERIA_LABELS[k]+': '+E.CRITERIA_LEVEL_NAMES[c[k]] for k in E.TEACHER_LEVEL_KEYS))
        if hasattr(owner,'ask_relief_box'):owner.ask_relief_box.setChecked(False);owner.ask_relief_box.hide()
    E.App.show_criteria=show_criteria
    return E


def common_criteria_dialog(owner,current):
    E=backend();dialog=QDialog(owner);dialog.setWindowTitle('학교 전체 공통 벌점 항목');v=QVBoxLayout(dialog)
    v.addWidget(ui_note('각 항목의 세기는 모든 교사에게 같은 기준으로 적용합니다. 점심 앞뒤 교시는 학교의 점심 위치를 따릅니다. 쏠림을 줄이는 방식과 교환 규칙은 자동 편성 화면에서 선택합니다.'))
    form=QFormLayout();controls={}
    for key in E.TEACHER_LEVEL_KEYS:
        box=QComboBox()
        for value in ('off','weak','normal','strong'):box.addItem(E.CRITERIA_LEVEL_NAMES[value],value)
        box.setCurrentIndex(box.findData(current[key]));form.addRow(E.CRITERIA_LABELS[key].replace('(4·5교시)','').replace('4·5교시','점심 앞뒤 교시'),box);controls[key]=box
    v.addLayout(form);buttons=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);buttons.accepted.connect(dialog.accept);buttons.rejected.connect(dialog.reject);v.addWidget(buttons)
    if not dialog.exec():return None
    return E.normalize_criteria(dict(current,**{key:box.currentData() for key,box in controls.items()},ask_relief=False,free_teacher='off',fairness='off'))


_policy_result_metrics=result_metrics
def result_metrics(path,roster,settings):
    metrics=_policy_result_metrics(path,roster,settings);book=load_workbook(path,read_only=True,data_only=True)
    try:
        if '선택형실행정보' in book:
            for record in metrics.values():record['policy_version']=POLICY_VERSION
    finally:book.close()
    return metrics


_policy_save_annual=save_annual
def save_annual(path,annual):
    data=copy.deepcopy(annual)
    for term in data['terms'].values():
        for entry in term.get('comparison_runs',[]):
            folder=Path(entry['manifest_path']).parent if entry.get('manifest_path') else None
            if folder:
                for key,name in (('table_bytes','TABLE.xlsx'),('subjects_bytes','t2.xlsx')):
                    if (folder/name).is_file():entry[key]=base64.b85encode((folder/name).read_bytes()).decode()
            files={}
            for rec in entry.get('manifest',{}).get('attempts',[]):
                p=Path(rec.get('path',''))
                if rec.get('path') and p.is_file():files[rec['id']]=base64.b85encode(p.read_bytes()).decode()
            if files:entry['result_files']=files
    return _policy_save_annual(path,data)


_policy_load_annual=load_annual
def load_annual(path,cache):
    annual=_policy_load_annual(path,cache)
    for term in annual['terms'].values():
        for entry in term.get('comparison_runs',[]):
            run_id=str(entry.get('manifest',{}).get('run_id',''))
            safe=re.sub(r'[^A-Za-z0-9_-]','_',run_id)[:90] or uid()
            folder=Path(cache)/'비교복원'/safe;folder.mkdir(parents=True,exist_ok=True)
            for key,name in (('table_bytes','TABLE.xlsx'),('subjects_bytes','t2.xlsx')):
                if entry.get(key):(folder/name).write_bytes(base64.b85decode(entry[key]))
            restored={}
            for ident,payload in entry.get('result_files',{}).items():
                safeid=re.sub(r'[^A-Za-z0-9_-]','_',ident)[:90]
                result=folder/(safeid+'.xlsx');result.write_bytes(base64.b85decode(payload));restored[ident]=str(result)
            for section in ('attempts','winners'):
                for rec in entry.get('manifest',{}).get(section,[]):
                    if rec.get('id') in restored:rec['path']=restored[rec['id']]
            entry['manifest_path']=str(folder/'비교실행.json');write_json(entry['manifest_path'],entry['manifest'])
    return annual


_PolicyGuidedWindow=GuidedWindow
class GuidedWindow(_PolicyGuidedWindow):
    def __init__(self,test_mode=False):
        self._policy_ready=False;self._policy_manifest=None;self._policy_input=None
        super().__init__(test_mode=test_mode)
        self._policy_ready=True;self.load_policy_controls();self.update_solver_runtime()

    def _guided_solver(self):
        super()._guided_solver()
        run=self.legacy.pages[6]
        self.policy_mode=QComboBox()
        for key,label in POLICY_MODES.items():self.policy_mode.addItem(label,key)
        self.policy_search=QComboBox();self.policy_search.addItem('여러 이동 배치 선별','screen');self.policy_search.addItem('회차별 충분히 개선','staged')
        self.policy_total=spin(1,1440,30);self.policy_total.setSuffix('분')
        self.policy_budget=QComboBox();self.policy_budget.addItem('전체 예산 나누기','total');self.policy_budget.addItem('모드마다 같은 예산','per_mode')
        self.policy_count=spin(1,12,6);self.policy_trial=spin(1,3600,90);self.policy_trial.setSuffix('초')
        self.policy_finalists=spin(1,5,2);self.policy_extend=spin(0,7200,180);self.policy_extend.setSuffix('초')
        self.policy_final=spin(0,14400,600);self.policy_final.setSuffix('초')
        self.policy_scope=QComboBox();self.policy_scope.addItem('동일 이동 배치에서 세 모드 비교','same');self.policy_scope.addItem('공통 이동 후보 목록에서 세 모드 비교','pool')
        self.policy_balance=QComboBox();self.policy_balance.addItem('전체 합 + 상위 부담 합','top');self.policy_balance.addItem('전체 합 + 공통 구간 추가','hinge')
        self.policy_adoption=QComboBox();self.policy_adoption.addItem('선택한 벌점 기준으로 후보 추천','policy');self.policy_adoption.addItem('4연속·하루 과부하 우선 비교','severe')
        self.policy_exchange=QCheckBox('보호 시간의 약한 부담 교환');self.policy_exchange.setChecked(True)
        self.policy_note=ui_note('같은 근무 부담은 공통 점수로 계산합니다. 자동 연강 배율·시수별 공정성 배율·교사별 할인을 적용하지 않습니다. 점심을 기준으로 연속 근무를 나누고 보호 시간과 인정 교환 몫을 별도 표시합니다.')
        run.insertWidget(0,ui_row(QLabel('벌점 기준'),self.policy_mode,QLabel('탐색 방식'),self.policy_search,None))
        run.insertWidget(1,ui_row(QLabel('시간 예산'),self.policy_total,self.policy_budget,None))
        run.insertWidget(2,self.policy_note)
        self.policy_advanced=QWidget();form=QFormLayout(self.policy_advanced)
        old_advanced=self.legacy.advanced.parentWidget()
        try:self.run_settings.toggled.disconnect(old_advanced.setVisible)
        except (RuntimeError,TypeError):pass
        old_advanced.hide()
        form.addRow('이동 후보 수',self.policy_count);form.addRow('후보당 첫 해·개선 합산',self.policy_trial)
        form.addRow('연장할 상위 후보 수',self.policy_finalists);form.addRow('상위 후보 추가 시간',self.policy_extend)
        form.addRow('최종 집중 개선 시간',self.policy_final);form.addRow('세 모드 비교 범위',self.policy_scope)
        form.addRow('균형 중시 내부 집계',self.policy_balance);form.addRow('실행 전 후보 채택 기준',self.policy_adoption);form.addRow(self.policy_exchange)
        form.addRow('이동 후보 생성 최대 시간',self.staged_seconds)
        self.policy_scroll=QScrollArea();self.policy_scroll.setWidgetResizable(True);self.policy_scroll.setWidget(self.policy_advanced);self.policy_scroll.setMaximumHeight(230)
        run.insertWidget(3,self.policy_scroll);self.policy_scroll.hide();self.run_settings.toggled.connect(self.policy_scroll.setVisible)
        self.next_candidate_button=btn('현재 후보 마치고 다음',lambda:self.guarded(self.next_policy_candidate))
        self.next_mode_button=btn('현재 모드 마치고 다음',lambda:self.guarded(self.next_policy_mode))
        run.insertWidget(2,ui_row(self.finish_button,self.next_candidate_button,self.next_mode_button,btn('후보 비교·선택',lambda:self.guarded(self.compare_policy_results)),None))
        self.legacy.preset.hide();self.legacy.preset.setCurrentIndex(3);self.legacy.advanced.hide()
        self.run_settings.setChecked(False)
        run.setSpacing(5)
        self.staged_rounds.hide()
        # 구형 설정 영역은 시간 예산이 중복 표기되지 않게 숨긴다.
        self.run_settings.setText('이동 후보·비교 세부 설정')
        for label in run.parentWidget().findChildren(QLabel) if run.parentWidget() else []:
            if label.text()=='탐색 강도':label.hide()
        for control in (self.policy_mode,self.policy_search,self.policy_budget,self.policy_scope,self.policy_balance,self.policy_adoption,self.policy_total,self.policy_count,self.policy_trial,self.policy_finalists,self.policy_extend,self.policy_final):
            signal=control.currentIndexChanged if isinstance(control,QComboBox) else control.valueChanged
            signal.connect(self.policy_controls_changed)
        self.policy_exchange.toggled.connect(self.policy_controls_changed)
        self.time_explanation.setText('엔진 안의 입력 검사·후보 생성·일반수업 탐색은 예산을 공유합니다. 화면의 사전 점검·이동 준비와 종료 검증·저장은 추가 시간이 들 수 있습니다. 후보당 시간은 첫 해와 개선의 합이며 남은 엔진 예산이 우선합니다.')

    def _guided_results(self):
        super()._guided_results()
        self.pages[6].insertWidget(0,ui_row(btn('후보 비교·선택',lambda:self.guarded(self.compare_policy_results)),
            btn('현재 본 결과 채택',lambda:self.guarded(self.adopt_viewed_policy_result)),
            btn('저장된 비교 결과 열기',lambda:self.guarded(self.open_policy_comparison)),None))

    def current_policy_controls(self):
        cfg=policy_config(self.legacy.table)
        cfg.update(mode=self.policy_mode.currentData(),search=self.policy_search.currentData(),total_seconds=self.policy_total.value()*60,
            budget_mode=self.policy_budget.currentData(),candidates=self.policy_count.value(),trial_seconds=self.policy_trial.value(),
            finalists=self.policy_finalists.value(),extend_seconds=self.policy_extend.value(),final_seconds=self.policy_final.value(),
            compare_scope=self.policy_scope.currentData(),balance=self.policy_balance.currentData(),adoption=self.policy_adoption.currentData(),exchange=self.policy_exchange.isChecked())
        return policy_config(values=cfg)

    def policy_controls_changed(self,*args):
        if not getattr(self,'_policy_ready',False) or self.loading:return
        write_json_sheet(self.legacy.table,POLICY_SHEET,self.current_policy_controls());self.mark();self.update_solver_runtime()

    def load_policy_controls(self):
        if not hasattr(self,'policy_mode'):return
        cfg=policy_config(self.legacy.table);old=self._policy_ready;self._policy_ready=False
        try:
            for key,widget in [('mode',self.policy_mode),('search',self.policy_search),('budget_mode',self.policy_budget),('compare_scope',self.policy_scope),('balance',self.policy_balance),('adoption',self.policy_adoption)]:widget.setCurrentIndex(widget.findData(cfg[key]))
            self.policy_total.setValue(max(1,math.ceil(cfg['total_seconds']/60)))
            for key,widget in [('candidates',self.policy_count),('trial_seconds',self.policy_trial),('finalists',self.policy_finalists),('extend_seconds',self.policy_extend),('final_seconds',self.policy_final)]:widget.setValue(cfg[key])
            self.policy_exchange.setChecked(cfg['exchange'])
        finally:self._policy_ready=old

    def stash(self):
        if getattr(self,'_policy_ready',False) and not self.loading:write_json_sheet(self.legacy.table,POLICY_SHEET,self.current_policy_controls())
        # 단순 후보 미리보기는 활성 결과 채택으로 저장하지 않는다.
        viewed=getattr(self.legacy,'result_path',None) if hasattr(self,'legacy') else None
        active=self.term.get('result') if hasattr(self,'legacy') else None
        if hasattr(self,'legacy'):
            if active:self.legacy.result_path=active
            else:self.legacy.__dict__.pop('result_path',None)
        try:return super().stash()
        finally:
            if hasattr(self,'legacy'):
                if viewed:self.legacy.result_path=viewed
                else:self.legacy.__dict__.pop('result_path',None)

    def restore_active(self):
        result=super().restore_active()
        if hasattr(self,'policy_mode'):self.load_policy_controls()
        self._policy_manifest=None
        entries=self.term.get('comparison_runs',[])
        if entries:self._policy_manifest=entries[-1]
        return result

    def guided_legacy_start(self,*args,**kwargs):
        if getattr(self,'_policy_ready',False):
            cfg=self.current_policy_controls();write_json_sheet(self.legacy.table,POLICY_SHEET,cfg)
            self.staged_rounds.setValue(min(8,cfg['candidates']))
            resume=getattr(self,'_policy_resume',None)
            if resume and Path(resume).is_file():self.legacy.start_from.setText(resume)
            elif self.term.get('result') and Path(self.term['result']).is_file():self.legacy.start_from.setText(self.term['result'])
            self._policy_input=policy_input_digest(self.legacy.table,self.legacy.subjects)
        return super().guided_legacy_start(*args,**kwargs)

    def update_solver_runtime(self,*args):
        if not getattr(self,'_policy_ready',False):return super().update_solver_runtime(*args)
        cfg=self.current_policy_controls();running=bool(self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning)
        preparing=getattr(self,'_preparing',False);modes=3 if cfg['mode']=='compare' else 1
        seconds=cfg['total_seconds']*(modes if cfg['budget_mode']=='per_mode' else 1)
        self.time_summary.setText(f'편성 엔진 예산 {duration_text(seconds)} · '+('3개 모드 순차 실행' if modes==3 else POLICY_MODES[cfg['mode']])+f'\n이동 후보 최대 {cfg["candidates"]}개 · 후보당 첫 해·개선 최대 {cfg["trial_seconds"]}초 · 상위 {cfg["finalists"]}개 연장 · 남은 전체 예산 우선')
        started=getattr(self,'_workflow_started',None)
        if started is not None:
            elapsed=(time.monotonic() if running or preparing else self._workflow_ended or time.monotonic())-started
            self.legacy.elapsed.setText('실제 경과 '+duration_text(elapsed)+' · 준비·검증·저장 포함')
        self.finish_button.setEnabled(running and not getattr(self.legacy,'run_kind',False) and not self._finish_requested)
        self.next_candidate_button.setEnabled(running and not getattr(self.legacy,'run_kind',False))
        self.next_mode_button.setEnabled(running and not getattr(self.legacy,'run_kind',False) and cfg['mode']=='compare')
        if self._finish_requested and running:self.solution_state.setText('전체 중단 요청 처리 중 · 확보한 완성 후보들을 검증·저장합니다.')
        elif preparing:self.solution_state.setText('입력·이동수업 준비 중 · 새 전체 시간표는 아직 없습니다.')
        elif running:self.solution_state.setText('완성 후보 확보 · 현재 후보를 마치거나 전체 중단 후 저장할 수 있습니다.' if self._has_feasible else '첫 완성 후보 탐색 중 · 아직 저장 가능한 새 전체 시간표가 없습니다.')
        for control in (self.policy_mode,self.policy_search,self.policy_budget,self.policy_total,self.policy_advanced):control.setEnabled(not running and not preparing)

    def next_policy_candidate(self):
        if self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning and getattr(self.legacy,'stop_file',None):
            Path(str(self.legacy.stop_file)+'.next').touch();self.solution_state.setText('현재 후보 마무리 요청 · 완성 해를 보존하고 다음 후보로 진행합니다.')

    def next_policy_mode(self):
        if self.legacy.process and self.legacy.process.state()!=QProcess.NotRunning and getattr(self.legacy,'stop_file',None):
            Path(str(self.legacy.stop_file)+'.nextmode').touch();self.solution_state.setText('현재 모드 마무리 요청 · 확보한 완성 후보를 보존하고 다음 모드로 진행합니다.')

    def process_done(self,code,status):
        # 부모의 자동 result_to_fixed 경로를 호출하지 않는다.
        backend().App.process_done(self.legacy,code,status);self._workflow_ended=time.monotonic()
        log=self.legacy.log.toPlainText();matches=re.findall(r'^\[비교파일\]\s*(.+)$',log,re.M)
        if matches:
            path=Path(matches[-1].strip());manifest=json.loads(path.read_text(encoding='utf-8'))
            entry=dict(manifest_path=str(path),manifest=manifest)
            self.term.setdefault('comparison_runs',[]).append(entry);self._policy_manifest=entry
            winners=manifest.get('winners',[])
            if winners:self.legacy.show_result(winners[0]['path'])
            self.mark();self.nav.setCurrentRow(6)
            text=f'완성 후보 {len([r for r in manifest["attempts"] if r.get("path")])}개 저장 · 비교 후 채택할 시간표를 선택하세요.' if winners else '완성 후보를 찾지 못했습니다. 비교 실행 기록을 확인하세요.'
            self.status.setText(text);self.solution_state.setText(text)
        else:
            self.solution_state.setText('입력 점검 완료.' if getattr(self.legacy,'run_kind',False) and code==0 else '실행 종료 · 결과와 실행 기록을 확인하세요.')
        self.update_solver_runtime()

    def open_policy_comparison(self):
        self.ensure_idle();path,_=QFileDialog.getOpenFileName(self,'비교 실행 열기','','비교 기록 (비교실행.json);;JSON (*.json)')
        if not path:return
        manifest=json.loads(Path(path).read_text(encoding='utf-8'))
        if manifest.get('schema')!=1 or 'attempts' not in manifest:raise ValueError('시간표 비교 실행 파일을 선택하세요.')
        self._policy_manifest=dict(manifest_path=str(path),manifest=manifest);self.compare_policy_results()

    def compare_policy_results(self):
        if not self._policy_manifest:
            entries=self.term.get('comparison_runs',[])
            if entries:self._policy_manifest=entries[-1]
        if not self._policy_manifest:
            self.status.setText('저장된 비교 실행이 없습니다. 자동 편성 후 후보를 비교할 수 있습니다.');return
        manifest=self._policy_manifest['manifest'];cfg=manifest['config'];unique={}
        for rec in manifest['attempts']:
            if not rec.get('path') or not Path(rec['path']).is_file():continue
            key=(rec['mode'],rec['candidate']);old=unique.get(key)
            if not old or policy_rank(rec['metrics'],rec['mode'],cfg)<policy_rank(old['metrics'],old['mode'],cfg):unique[key]=rec
        records=list(unique.values());dialog=QDialog(self);dialog.setWindowTitle('완성 시간표 후보 비교 · 선택 후 채택');v=QVBoxLayout(dialog)
        v.addWidget(ui_note('서로 다른 모드의 자체 점수는 직접 비교하지 않습니다. 공통 근무 지표와 실행 전 채택 기준으로 선택하세요. 후보 열기는 입력을 고정하지 않습니다.'))
        heads=['벌점 모드','이동 배치','전체 공통 부담','최대 개인 부담','상위 부담 합','4연속 이상','6시간 이상 일수','탐색 초','상태']
        grid=QTableWidget(len(records),len(heads));grid.setHorizontalHeaderLabels(heads);grid.setEditTriggers(QAbstractItemView.NoEditTriggers);grid.setSelectionBehavior(QAbstractItemView.SelectRows)
        for i,r in enumerate(records):
            m=r['metrics'];vals=[POLICY_MODES[r['mode']],r['candidate'],m['total'],m['max_cost'],m['top_sum'],m['run4'],m['day6'],round(r['cumulative_seconds'],1),r['end_reason']]
            for j,value in enumerate(vals):grid.setItem(i,j,QTableWidgetItem(str(value)))
        grid.resizeColumnsToContents();v.addWidget(grid);reason=QLineEdit();reason.setPlaceholderText('채택 사유: 예) 심한 연강과 시설 공유가 적음');v.addWidget(reason)
        def selected():
            row=grid.currentRow()
            if row<0:raise ValueError('후보 한 행을 선택하세요.')
            return records[row]
        def view():self.legacy.show_result(selected()['path'])
        def adopt():
            self.adopt_policy_result(selected()['path'],reason.text().strip());dialog.accept()
        def resume():
            rec=selected()
            if manifest['input_digest']!=policy_input_digest(self.legacy.table,self.legacy.subjects):raise ValueError('입력이 바뀌었습니다. 이 비교를 저장한 원래 연간 작업을 여세요.')
            self._policy_resume=rec['path'];self.policy_mode.setCurrentIndex(self.policy_mode.findData(rec['mode']))
            self.legacy.start_from.setText(rec['path']);dialog.accept();self.status.setText('저장 배치를 다음 탐색의 힌트로 지정했습니다. 자동 편성을 실행하면 새 탐색을 시작합니다.');self.nav.setCurrentRow(4)
        v.addWidget(ui_row(btn('시간표 열어 보기',lambda:self.guarded(view)),btn('이 결과 채택',lambda:self.guarded(adopt)),btn('이 후보에서 추가 탐색',lambda:self.guarded(resume)),btn('닫기',dialog.reject),None))
        if records:grid.selectRow(0)
        dialog.resize(1180,520);dialog.exec()

    def adopt_viewed_policy_result(self):
        path=getattr(self.legacy,'result_path',None)
        if not path:raise ValueError('먼저 결과를 선택하세요.')
        reason='담당자 선택'
        if not self.test_mode:
            reason,ok=QInputDialog.getText(self,'결과 채택','채택 사유를 기록하세요.')
            if not ok:return
        self.adopt_policy_result(path,reason.strip())

    def adopt_policy_result(self,path,reason=''):
        self.ensure_idle()
        if not reason and not self.test_mode:raise ValueError('채택 사유를 한 줄 적어 주세요.')
        book=load_workbook(path,read_only=True)
        identity=read_json_sheet(book,'편성후보정보',{});book.close()
        if identity and identity.get('input_digest')!=policy_input_digest(self.legacy.table,self.legacy.subjects):
            adopted=self.term.get('adopted_candidate',{});entry=self._policy_manifest
            unchanged=adopted.get('run_id')==identity.get('run_id') and self.term.get('adopted_work_signature')==work_signature(self.term,self.legacy.table,self.legacy.subjects)
            if not unchanged or not entry:raise ValueError('후보를 만든 원본과 현재 입력이 다릅니다. 해당 비교를 저장한 연간 작업을 열어 채택하세요.')
            folder=Path(entry['manifest_path']).parent;a=load_workbook(folder/'TABLE.xlsx');b=load_workbook(folder/'t2.xlsx')
            if policy_input_digest(a,b)!=identity['input_digest']:raise ValueError('원본 스냅샷을 확인할 수 없습니다.')
            self.legacy.table,self.legacy.subjects=a,b;self.legacy.settings=backend().read_settings(a)[0];self.legacy.rebuild()
        self._student_audit=None
        audit=student_timetable_audit(self.term,path,self.legacy.table,self.legacy.subjects)
        if audit['available'] and audit['issues']:raise ValueError('학생 시간표 검증 오류가 있어 채택할 수 없습니다.')
        # 이 버튼 자체가 입력 반영 요청이다. 같은 가져오기 확인 창을 다시 띄우지 않는다.
        old_test=self.legacy.test_mode
        try:
            self.legacy.test_mode=True;imported=self.legacy.result_to_fixed(path)
            if not isinstance(imported,dict):raise RuntimeError('선택 결과를 고정 입력으로 가져오지 못했습니다. 실행 기록을 확인하세요.')
        finally:self.legacy.test_mode=old_test
        self.term['result']=str(path);self.legacy.show_result(path);self.stash()
        self.term['result_signature']=work_signature(self.term,self.legacy.table,self.legacy.subjects)
        self.term['adopted_work_signature']=self.term['result_signature']
        self.term['metrics']=result_metrics(path,self.term['roster'],self.legacy.settings)
        self.term['adopted_candidate']=dict(identity,reason=reason or '담당자 선택',adopted_at=time.strftime('%Y-%m-%d %H:%M:%S'))
        if self._policy_manifest:
            self._policy_manifest['manifest']['adopted']=self.term['adopted_candidate']
            write_json(self._policy_manifest['manifest_path'],self._policy_manifest['manifest'])
            comparison=Path(self._policy_manifest['manifest_path']).with_name('후보비교.xlsx');policy_comparison_book(comparison,self._policy_manifest['manifest'])
        self.add_comparison();self.mark();self._sync_result_files();self.status.setText('선택한 결과를 채택했습니다. 부분 수정 화면에서 바꿀 칸만 비운 뒤 다시 편성할 수 있습니다.')

# 4.0: 부분 수정에서 지우지 않은 이동수업도 위치를 유지한다.
PARTIAL_EDIT_SHEET='부분수정기준'


def build_policy_reference(E,d,puzzles,bt,candidates,plan):
    """이동 후보마다 달라지지 않는 사용자 고정 조건으로만 불가피 비용을 정한다."""
    certain=defaultdict(set);moving_codes={(u['grade'],code) for u in plan['units'] for code in u['codes']}
    moving_counts=Counter();constant_counts=Counter()
    for u in plan['units']:
        for t in u['teachers']:
            moving_counts[t]+=1
            if u.get('locked'):certain[t].add(u['slot'])
    for (t,s),details in E.TEACHER_FIXED_DETAILS.items():
        keep=[a for a in details if a.get('source') in ('회의','반별 이동수업','이동수업 전체 교사') and (a.get('grade'),str(a.get('code',''))) not in moving_codes]
        if keep:certain[t].add(s);constant_counts[t]+=1
    for fx in E.FIXED_SUBJECT_CELLS:
        owners={p['teacher'] for p in puzzles if p['grade']==fx['grade'] and p['class']==fx['cls'] and p['subject']==fx['subject'] and (not fx['teacher'] or p['teacher']==fx['teacher'])}
        if len(owners)==1:certain[next(iter(owners))].add(fx['slot'])
    for p in puzzles:
        if len(candidates.get(p['id'],[]))==1:certain[p['teacher']].add(candidates[p['id']][0])
    # 원래 이동 위치 때문에만 강제된 일반 후보는 전역 하한으로 쓰지 않는다.
    # 단일 후보 중에도 이동을 자유롭게 다시 배치할 수 있으면 보수적으로 과목 고정만 인정한다.
    if any(not u.get('locked') for u in plan['units']):
        fixed_normal=defaultdict(set)
        for fx in E.FIXED_SUBJECT_CELLS:
            owners={p['teacher'] for p in puzzles if p['grade']==fx['grade'] and p['class']==fx['cls'] and p['subject']==fx['subject'] and (not fx['teacher'] or p['teacher']==fx['teacher'])}
            if len(owners)==1:fixed_normal[next(iter(owners))].add(fx['slot'])
        for t in list(certain):
            locked_move={u['slot'] for u in plan['units'] if u.get('locked') and t in u['teachers']}
            constants={s for (name,s),details in E.TEACHER_FIXED_DETAILS.items() if name==t and any(a.get('source') in ('회의','반별 이동수업','이동수업 전체 교사') and (a.get('grade'),str(a.get('code',''))) not in moving_codes for a in details)}
            certain[t]=fixed_normal[t]|locked_move|constants
    teachers=set(bt)|set(moving_counts)|set(constant_counts);determined=set();categories={}
    for t in teachers:
        needed=len(bt.get(t,[]))+moving_counts[t]+constant_counts[t]
        if needed and len(certain[t])==needed:determined.add(t)
        possible={(pid,s):0 for pid in bt.get(t,[]) for s in candidates.get(pid,[])}
        vals=policy_monotone_bound(E,t,certain[t],d['slots'],bt,d['busy'],possible)
        # 육아시간의 기회 비율 문턱은 이동 후보마다 달라질 수 있다. 이 세 항목은 과대 하한을 피한다.
        if t in E.Y_MOVE_TEACHERS:
            for key in ('4교시 과다','5교시 과다','다중 위반 가중'):vals[key]=0
        categories[t]=vals
    inline=set(E.TABLE_CLASS_TEACHER_BLOCKS)-set(d.get('rule_blocks',set()))
    return dict(categories=categories,determined=determined,certain={t:sorted(v) for t,v in certain.items()},inline=sorted(inline),scope='사용자 고정·금지·잠금 기준, 모든 이동 후보와 모드에 공통')


def preserve_inline_bans(E,table,inline,slots):
    if not inline:return
    ws=E.ban_sheet(table);found={tuple(row[:4]) for row in list(ws.values)[1:]};info={i['slot_id']:i for i in slots}
    for t,g,c,s in inline:
        row=[t,f'{g}-{c}',info[s]['day'],info[s]['period']]
        if tuple(row) not in found:ws.append(row+['고정 배치표에 직접 입력한 교사명']);found.add(tuple(row))


_v4_active_input=policy_active_input
def policy_active_input(E,d,plan,placement,args):
    reference=getattr(E,'POLICY_REFERENCE',None)
    if reference is not None:inline=reference.get('inline',[])
    else:
        E.load_inputs(d['wb'],args.t2,E);inline=set(E.TABLE_CLASS_TEACHER_BLOCKS)-set(d.get('rule_blocks',set()))
    if inline:
        table=E.copy_book(d['wb']);preserve_inline_bans(E,table,inline,d['slots']);d=dict(d,wb=table)
    return _v4_active_input(E,d,plan,placement,args)


def partial_movement_locks(table):
    cfg=read_json_sheet(table,PARTIAL_EDIT_SHEET,{})
    return dict(cfg.get('pins',{})) if cfg.get('active') else {}


def capture_partial_baseline(table,path=''):
    positions=occurrence_positions(table);meta=read_json_sheet(table,'연간이동구조',{})
    original={}
    for o in meta.get('occurrences',[]):
        if o['id'] in positions:original[o['id']]=dict(grade=o['grade'],day=positions[o['id']][0],period=positions[o['id']][1])
    legacy=[]
    if not meta.get('occurrences'):
        E=backend();ws=table['Sheet1'];cols={c.column:E.slot_key(c.value) for c in ws[1] if E.slot_key(c.value)}
        for row in ws.iter_rows(min_row=2):
            home=E.class_key(row[0].value)
            if home:
                for cell in row[1:]:
                    code=str(cell.value or '').strip()
                    if cell.column in cols and E.is_ascii_move_code(code) and not E.is_meeting_code(code):
                        legacy.append(dict(grade=home[0],home=home[1],day=cols[cell.column][0],period=cols[cell.column][1],code=code))
    cfg=dict(schema=1,active=False,source_result=str(path),original=original,pins={},released=[],legacy=legacy)
    write_json_sheet(table,PARTIAL_EDIT_SHEET,cfg);return cfg


def partial_release_closure(table,selected):
    """동시수업 연결과 실제 두 시간 연강을 함께 풀되 다른 요일의 단독 수업은 유지한다."""
    meta=read_json_sheet(table,'연간이동구조',{});occ=meta.get('occurrences',[])
    original=read_json_sheet(table,PARTIAL_EDIT_SHEET,{}).get('original',{})
    current=occurrence_positions(table);where={key:(v['day'],int(v['period'])) for key,v in original.items()}
    where.update({key:tuple(value) for key,value in current.items()})
    released=set(selected);changed=True
    while changed:
        before=set(released)
        sync={o['sync'] for o in occ if o['id'] in released}
        released.update(o['id'] for o in occ if o['sync'] in sync)
        for spec in moving_block_specs(table):
            members=[o for u,o in spec['members']]
            for a in members:
                if a['id'] not in released or a['id'] not in where:continue
                da,pa=where[a['id']]
                for b in members:
                    if b['id'] in where:
                        db,pb=where[b['id']]
                        if da==db and abs(pa-pb)==1:released.add(b['id'])
        changed=before!=released
    return released


def partial_edit_changes(table,subjects,settings,cells,value='',all_participants=True):
    """Delete・교사 이름 덮어쓰기 시 이동 묶음을 화면에서 함께 비운다."""
    E=backend();changes=E.paint_changes(table,subjects,settings,cells,value,all_participants)
    if E.is_ascii_move_code(str(value or '')) or is_block_name_for_partial(E,value):return changes
    ws=table['Sheet1'];meta=read_json_sheet(table,'연간이동구조',{});selected=set()
    by_code={(o['grade'],o['code']):o for o in meta.get('occurrences',[])}
    for r,c in cells:
        home=E.class_key(ws.cell(r,1).value);code=str(ws.cell(r,c).value or '').strip()
        if home and (home[0],code) in by_code:selected.add(by_code[home[0],code]['id'])
    if not selected:return changes
    released=partial_release_closure(table,selected);positions=occurrence_positions(table)
    explicit=E.read_move_locks(table)
    for o in meta.get('occurrences',[]):
        if o['id'] in released and o['id'] in positions and (o['grade'],positions[o['id']][0],int(positions[o['id']][1])) in explicit:
            raise ValueError('이 이동수업은 사용자가 잠근 시간입니다. 이동수업 시간 잠금을 해제한 뒤 비우세요.')
    keys={(o['grade'],o['code']) for o in meta.get('occurrences',[]) if o['id'] in released}
    for row in ws.iter_rows(min_row=2):
        home=E.class_key(row[0].value)
        if home:
            for cell in row[1:]:
                if (home[0],str(cell.value or '').strip()) in keys:changes.setdefault((cell.row,cell.column),None)
    return changes


def is_block_name_for_partial(E,value):
    return bool(str(value or '').strip()) and E.is_block_label(str(value))


def prepare_partial_edit(term,table,subjects):
    """고정은 실제 셀에 남긴다. 이동수업에는 이번 부분 편성에서만 쓰는 위치 고정을 둔다."""
    E=backend();cfg=read_json_sheet(table,PARTIAL_EDIT_SHEET,{})
    if not cfg:return None
    meta=read_json_sheet(table,'연간이동구조',{});occ=meta.get('occurrences',[]);ws=table['Sheet1']
    cols={E.slot_key(c.value):c.column for c in ws[1] if E.slot_key(c.value)}
    rows={E.class_key(row[0].value):row[0].row for row in ws.iter_rows(min_row=2) if E.class_key(row[0].value)}
    if not occ and cfg.get('legacy'):
        for r in cfg['legacy']:
            row=rows.get((r['grade'],r['home']));col=cols.get((r['day'],int(r['period'])))
            if row is None or col is None or str(ws.cell(row,col).value or '')!=r['code']:
                raise ValueError('구형 파일의 이동수업은 차수 연결 정보가 없어 직접 비운 뒤 자동 복구할 수 없습니다. 이동수업 화면에서 차수 구조를 연결해 다시 저장하세요. 일반수업의 부분 수정은 가능합니다.')
        cfg.update(active=True);write_json_sheet(table,PARTIAL_EDIT_SHEET,cfg);term['placement_mode']='partial';return cfg
    positions=occurrence_positions(table);released=set(cfg.get('released',[]))
    for o in occ:
        p=positions.get(o['id']);col=cols.get(tuple(p)) if p else None
        complete=col is not None and all((o['grade'],c) in rows and str(ws.cell(rows[o['grade'],c],col).value or '').strip()==o['code'] for c in o['participants'])
        if not complete:released.add(o['id'])
    released=partial_release_closure(table,released)
    codes={(o['grade'],o['code']) for o in occ if o['id'] in released}
    for row in ws.iter_rows(min_row=2):
        home=E.class_key(row[0].value)
        if home:
            for cell in row[1:]:
                if (home[0],str(cell.value or '').strip()) in codes:cell.value=None
    pins={o['id']:dict(grade=o['grade'],day=positions[o['id']][0],period=int(positions[o['id']][1])) for o in occ if o['id'] not in released and o['id'] in positions}
    cfg.update(active=True,pins=pins,released=sorted(released));write_json_sheet(table,PARTIAL_EDIT_SHEET,cfg)
    term['placement_mode']='partial'
    if released:term['moves_dirty']=True
    return cfg


_v4_structured_plan=structured_move_plan
def structured_move_plan(d,grades):
    plan=_v4_structured_plan(d,grades);pins=partial_movement_locks(d['wb'])
    partial=read_json_sheet(d['wb'],PARTIAL_EDIT_SHEET,{})
    if not pins:
        if partial.get('active') and partial.get('legacy'):
            positions={(r['grade'],r['day'],int(r['period'])) for r in partial['legacy']}
            for u in plan['units']:
                if (u['grade'],u['day'],int(u['period'])) in positions:u['allowed']=[u['slot']] if u['slot'] in u['allowed'] else [];u['locked']=True
            plan['fatal']=plan['fatal'] or any(not u['allowed'] for u in plan['units'])
        return plan
    meta=read_json_sheet(d['wb'],'연간이동구조',{});bycode={(o['grade'],o['code']):o for o in meta.get('occurrences',[])}
    at={(i['day'],i['period']):i['slot_id'] for i in d['slots']}
    for u in plan['units']:
        refs=[pins[bycode[u['grade'],c]['id']] for c in u['codes'] if (u['grade'],c) in bycode and bycode[u['grade'],c]['id'] in pins]
        if refs:
            targets={at.get((p['day'],int(p['period']))) for p in refs};target=next(iter(targets)) if len(targets)==1 else None
            u['allowed']=[target] if target in u['allowed'] else [];u['locked']=True
            if not u['allowed']:plan['issues'].append(backend().issue('치명적','부분 수정 유지 위치 충돌','남겨 둔 이동수업 위치가 새 금지·고정 조건과 충돌합니다. 바꿀 이동 묶음을 비우거나 조건을 조정하세요.'))
    plan['fatal']=any(i['level']=='치명적' for i in plan['issues']);return plan


_v4_backend=backend
def backend():
    E=_v4_backend();E.move_structure=structured_move_plan
    if getattr(E,'V4_EDIT_INSTALLED',False):return E
    E.V4_EDIT_INSTALLED=True
    original_collect=E.collect_all_teacher_names
    E.collect_all_teacher_names=lambda subjects,moves:original_collect(subjects,moves)|set(E.TEACHER_ROSTER)
    old_score_html=E.score_table_html
    def score_html(book):
        if '선택형실행정보' not in book:return old_score_html(book)
        from html import escape
        items,groups=E.score_parts(book);rows=''.join('<tr><td>'+escape(str(k))+'</td><td align="right">'+format(v,',.0f')+'</td></tr>' for k,v in items.items())
        teacher_rows=''
        if '교사패널티분석' in book:
            values=list(book['교사패널티분석'].values);head=list(values[0]);L=E.read_settings(book)[0]['lunch_after'];labels=policy_period_labels(L)
            for key in E.TEACHER_ITEMS:
                label=labels.get(key,key);column=label if label in head else key
                if column in head:
                    i=head.index(column);total=sum(r[i] for r in values[1:] if isinstance(r[i],(int,float)))
                    teacher_rows+='<tr><td>'+escape(label)+'</td><td align="right">'+format(total,',.0f')+'</td></tr>'
        return '<table><tr><td valign="top"><b>공통 목적값 구성</b><table>'+rows+'<tr><td><b>합계</b></td><td>'+format(groups['total'],',.0f')+'</td></tr></table></td><td width="30"></td><td valign="top"><b>실제 교사 부담</b><table>'+teacher_rows+'</table></td></tr></table>'
    E.score_table_html=score_html
    original_paint=E.paint_changes
    def paint(table,subjects,settings,cells,value,all_participants=True):
        # 원래 함수와 이 모듈의 확장 함수를 분리해 재귀를 막는다.
        saved=E.paint_changes;E.paint_changes=original_paint
        try:return partial_edit_changes(table,subjects,settings,cells,value,all_participants)
        finally:E.paint_changes=saved
    E.paint_changes=paint;E.services.paint_changes=paint
    return E


_v4_write_candidate=write_policy_candidate
def policy_period_labels(lunch):
    return {'4교시 과다':f'점심 전({lunch}교시) 과다','5교시 과다':f'점심 후({lunch+1}교시) 과다','4·5교시 연강':f'점심 전후({lunch}·{lunch+1}교시) 근무'}


def write_policy_candidate(E,d,puzzles,x,result,meta,cfg,folder,identity):
    # 결과 칸을 다른 교사가 채워도 직접 입력한 교사 금지 조건을 잃지 않는다.
    inline=set(E.TABLE_CLASS_TEACHER_BLOCKS)-set(d.get('rule_blocks',set()))
    path=_v4_write_candidate(E,d,puzzles,x,result,meta,cfg,folder,identity)
    book=load_workbook(path)
    if '교사패널티분석' in book:
        labels=policy_period_labels(d['settings']['lunch_after'])
        for cell in book['교사패널티분석'][1]:
            if cell.value in labels:cell.value=labels[cell.value]
    if '배치금지' in book:del book['배치금지']
    ws=book.create_sheet('배치금지');ws.append(E.BAN_HEADERS)
    if '배치금지' in d['wb']:
        for row in list(d['wb']['배치금지'].values)[1:]:ws.append(list(row))
    found={tuple(row[:4]) for row in list(ws.values)[1:]};slots={i['slot_id']:i for i in d['slots']}
    for teacher,g,c,s in sorted(inline):
        row=[teacher,f'{g}-{c}',slots[s]['day'],slots[s]['period']]
        if tuple(row) not in found:ws.append(row+['고정 배치표에 직접 입력한 교사명']);found.add(tuple(row))
    E.style_sheet(ws);book.save(path);book.close();return path


_V4GuidedWindow=GuidedWindow
class GuidedWindow(_V4GuidedWindow):
    def restore_active(self):
        result=super().restore_active()
        if self.term.get('result') and PARTIAL_EDIT_SHEET not in self.legacy.table:
            before=work_signature(self.term,self.legacy.table,self.legacy.subjects)
            fresh=self.term.get('result_signature')==before
            capture_partial_baseline(self.legacy.table,self.term['result'])
            if fresh:
                self.term['result_signature']=work_signature(self.term,self.legacy.table,self.legacy.subjects)
                if self.term.get('adopted_candidate'):self.term['adopted_work_signature']=self.term['result_signature']
        return result

    def run(self):
        self.ensure_idle();self.term['placement_mode']='partial'
        if PARTIAL_EDIT_SHEET not in self.legacy.table:capture_partial_baseline(self.legacy.table,self.term.get('result',''))
        return super().run()

    def guided_show_result(self,path):
        result=super().guided_show_result(path);book=getattr(self.legacy,'result_wb',None)
        if book is not None and '선택형실행정보' in book:
            fields={str(r[0]):r[1] for r in book['선택형실행정보'].values if r and r[0]}
            self.legacy.fairness.setText('결과 모드: '+str(fields.get('mode_name',''))+' · '+str(fields.get('policy_version',''))+'\n'+self.legacy.fairness.text())
        return result

    def _guided_edit(self):
        super()._guided_edit()
        self.pages[5].insertWidget(0,ui_note('부분 재편성: 지우지 않은 수업은 유지합니다. 교사 이름을 적으면 해당 반·교시의 그 교사 배치만 금지합니다. 이동수업 삭제는 연결 반·실제 연강 묶음에 함께 적용됩니다. 실행 중에는 중단·저장 후 수정하세요.'))

    def _guided_results(self):
        super()._guided_results()
        self.pages[6].insertWidget(0,ui_note('이 화면은 결과 보기입니다. 바꾸려면 [이 결과 수정하기] → 수정 화면에서 칸 비우기·교사 금지 입력 → [고정 유지 · 부분 재편성]을 사용하세요.'))

    def adopt_policy_result(self,path,reason=''):
        result=super().adopt_policy_result(path,reason)
        capture_partial_baseline(self.legacy.table,path);self.stash()
        self.term['result_signature']=work_signature(self.term,self.legacy.table,self.legacy.subjects)
        self.term['adopted_work_signature']=self.term['result_signature']
        return result

    def edit_selected_result(self):
        self.ensure_idle();path=getattr(self.legacy,'result_path',None)
        if not path:raise ValueError('수정할 결과를 먼저 선택하세요.')
        self.adopt_policy_result(path,'선택한 결과에서 부분 수정 시작');self.term['placement_mode']='partial';self.nav.setCurrentRow(5)
        self.status.setText('지우지 않은 수업은 유지합니다. 바꿀 칸만 비우고 [고정 유지 · 부분 재편성]을 실행하세요. 이동수업은 연결 반·실제 연강 묶음을 함께 비웁니다.')

    def start_preparation(self,run=True):
        self.ensure_idle()
        if getattr(self,'_fresh_requested',False):
            if PARTIAL_EDIT_SHEET in self.legacy.table:del self.legacy.table[PARTIAL_EDIT_SHEET]
            self.term['placement_mode']='fresh'
        else:prepare_partial_edit(self.term,self.legacy.table,self.legacy.subjects)
        return super().start_preparation(run)

    def clear_cells(self):
        self.ensure_idle();return super().clear_cells()


def main():
 E=backend();configure_windows_backend(E)
 if any(flag in sys.argv for flag in ('--engine-only','--check-only','--help','-h')):return E.main()
 app=QApplication(sys.argv);E.configure_application(app);window=GuidedWindow();window.show();return app.exec()

if __name__=='__main__':sys.exit(main())
