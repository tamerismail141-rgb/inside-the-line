"""The Third Bell: original 3D duel. English narration, Arabic subtitles."""
import json, os
def S(k,lines,short=False): return dict(art=dict(three=k),lines=lines,short=short,head="THE THIRD BELL")
scenes=[
 S("intro",[("In a dry reservoir, two bells have already rung.","في خزان جاف، دق الجرس مرتين."),("Sefa, a courier with two staves, wants her town's water back.","سيفا، ساعية البريد ذات العصوين، تريد استعادة ماء بلدتها."),("Vhal, a debt collector, has never left a debt unpaid.","وفال، جابي الديون، لم يترك دينًا قط.")],True),
 S("contact",[("They trade blows. Where she passes, she leaves chalk marks.","يتبادلان الضربات، وتترك هي علامات طباشير أينما مرت."),("She can jump to any mark in an instant.","وتستطيع القفز إلى أي علامة في لحظة.")],True),
 S("words",[("Then Vhal speaks, almost politely.","ثم يتكلم فال بأدب."),("Settle up at the third bell, he says.","يقول: نصفي الحساب عند الجرس الثالث."),("Every blow he lands will land again. Even if he is asleep.","كل ضربة أصابها بها ستعود، حتى لو كان فاقد الوعي.")],True),
 S("blink",[("Sefa sees one second into his future.","ترى سيفا ثانية من مستقبله."),("She vanishes, and strikes from behind.","تختفي، ثم تضربه من الخلف.")],True),
 S("quake",[("Vhal turns his skin to iron and splits the floor.","يحول فال جلده إلى حديد ويشق الأرض."),("But while he is iron, his feet cannot move.","لكن قدميه لا تتحركان وهو حديد.")],True),
 S("trap",[("She sees it. Three marks, three angles, again and again.","تنتبه لذلك: ثلاث علامات، وثلاث زوايا، مرة بعد مرة."),("For the first time, the collector looks beaten.","ولأول مرة يبدو الجابي مهزومًا.")],True),
 S("chalk",[("To draw one last mark on his coat, she takes a punch she could have dodged.","لترسم علامة أخيرة على معطفه، تتلقى لكمة كان يمكنها تفاديها.")]),
 S("strike",[("She jumps to that mark from above, and brings both staves down.","تقفز إلى تلك العلامة من الأعلى، وتهوي بالعصوين.")]),
 S("silence",[("Vhal falls. He does not move. She has won.","يسقط فال بلا حراك. لقد انتصرت.")]),
 S("bell",[("Then the third bell rings.","ثم يدق الجرس الثالث.")]),
 S("fall",[("Every blow returns at once. Fifty three points of damage.","تعود كل الضربات دفعة واحدة: ثلاث وخمسون نقطة من الأذى."),("She had only forty seven left.","ولم يبق لها سوى سبع وأربعين.")]),
 S("after",[("Sefa does not get up.","لا تنهض سيفا."),("That one punch was the difference. Without it, she would have lived.","تلك اللكمة وحدها صنعت الفرق، فلولاها لنجت."),("Would you have taken it?","هل كنت ستتلقاها؟")]),
]
json.dump(dict(id="t01-third-bell",story=True,title="الجرس الثالث | معركة ثلاثية الأبعاد بنهاية صادمة | The Third Bell",short_title="من سيسقط قبل الجرس؟",
  description="معركة خيالية أصلية برسوم ثلاثية الأبعاد بسيطة. صوت إنجليزي وترجمة عربية.\nAn original 3D duel where the rules decide the winner.",
  tags=["معركة","رسوم ثلاثية الأبعاد","قصة خيالية","3D animation","original fight"],sources=[],
  thumb=dict(art=dict(three="trap"),lines=["الجرس","الثالث"]),scenes=scenes),
  open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"t01-third-bell.json"),"w"),ensure_ascii=False,indent=1)
