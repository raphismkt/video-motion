scenes([[0,2.6],[2.6,5.4],[5.4,7.9],[7.9,10.5]]);
say("a",.15,1.3);ringTo("r1",.2,86,1.6);draw("q1",1.35,.5);
say("b",2.8,3.7);tilt("#tb",2.65,2.7);rise("#p1",3.1);rise("#p2",3.35);fly("#h",3.4);click("#h",4.05);check("p1",4.12);M.to("#h",{y:195,duration:.4,ease:"power3.inOut"},4.3);click("#h",4.75);check("p2",4.82);
say("c",5.55,6.5);pop("#bt",5.55);ringTo("r3b",5.6,100,.4);ringTo("r3",5.8,100,1.6,"power1.in");count("num",5.8,1.6,1,100);
say("d",8.05,8.8);rise("#in",8.05);const A="sua ideia",B="sua marca";type("int",[...[8,7,6,5,4].map((n,i)=>[8.75+i*.08,A.slice(0,n)]),...[5,6,7,8,9].map((n,i)=>[9.2+i*.09,B.slice(0,n)])]);draw("q4",9.7,.5);
finish(10.5);
