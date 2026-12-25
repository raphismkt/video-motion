"""Exemplo neutro de 10,5 s. Copie a pasta, troque textos, BRAND (kit.py) e tempos (film.js)."""
from kit import *
page([
 scene('li', obj('cal',150,430,470,9,.1), obj('cal',900,1560,760,5,.55), ring('r1',540,950,430,'#00000022',3), text('a',850,112,'Toda semana','a *mesma ideia*'), scribble('q1',330,1110,430)),
 scene('li', obj('star',970,215,470,10,.3), obj('star',130,1590,640,6,.7), text('b',430,100,'Dá pra ser *melhor.*'), '<div class="tilt" id="tb">', pill('p1',760,'pen','planejar'), pill('p2',960,'star','criar'), '</div>', cursor('h',300,850)),
 scene('dk', text('c',400,112,'Um passo','*de cada vez.*'), ring('r3b',540,1130,300,'#ffffff18',14), ring('r3',540,1130,300,'var(--b)',14), button('bt',540,1130,210,'<span id="num">1%</span>')),
 scene('li', obj('heart',110,400,430,10,.2), obj('heart',980,1640,620,7,.65), text('d',620,104,'Agora com','*o seu nome:*'), typed('in',980,'sua ideia'), scribble('q4',325,1220,430)),
], 10.5)
