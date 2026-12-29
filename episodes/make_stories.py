"""Original three-part story (fiction). Each line is (English narration, Arabic subtitle)."""
import json, os
def S(art,lines,short=False): return dict(art=art,lines=lines,short=short)

P1=[
 S(dict(man=True,coat="man"),[("Every Friday, an old man sits on the same bench at Millbrook station.","كل يوم جمعة، يجلس رجل عجوز على المقعد نفسه في محطة ميلبروك."),
   ("On his knees, he holds a small yellow raincoat.","وعلى ركبتيه معطف مطر أصفر صغير.")],True),
 S(dict(man=True,coat="man",woman="stand"),[("Nora was new at the ticket window.","كانت نورا جديدة في شباك التذاكر."),
   ("She walked over and asked who he was waiting for.","اقتربت منه وسألته: من تنتظر؟")],True),
 S(dict(man=True,coat="man",woman="sit",child=True),[("My little girl, he said. She comes home from school on the five fifteen.","قال: ابنتي الصغيرة. تعود من المدرسة في قطار الخامسة والربع."),
   ("She is seven. She hates getting wet.","عمرها سبع سنوات، وتكره أن تبتل.")],True),
 S(dict(man=True,coat="man",woman="sit",train="arrive"),[("At five fifteen, the train arrived.","في الخامسة والربع وصل القطار."),
   ("The doors opened. No child stepped out.","انفتحت الأبواب، ولم ينزل أي طفل.")]),
 S(dict(man=True,coat="man",woman="sit",train="leave"),[("He did not look surprised. He only smiled.","لم يبدُ عليه الاستغراب، بل ابتسم فقط."),
   ("She must have missed it, he said. She will be on the next one.","قال: لا بد أنه فاتها. ستأتي في القطار التالي.")]),
 S(dict(man=True,coat="man",woman="sit",sky="night"),[("Nora stayed with him until the sky turned dark.","بقيت نورا بجانبه حتى أظلمت السماء."),
   ("There was no next one.","لم يكن هناك قطار تالٍ.")]),
 S(dict(man=False,woman="stand",sky="night"),[("That night, the station master stopped her at the door.","في تلك الليلة استوقفها ناظر المحطة عند الباب."),
   ("Do not ask him about the girl, he said.","قال لها: لا تسأليه عن البنت."),
   ("No school train has stopped here in twenty years.","لم يتوقف هنا قطار مدارس منذ عشرين سنة.")],True),
 S(dict(man=True,coat="man",woman="sit",sky="night"),[("Part two arrives on Monday. Subscribe, so you do not miss it.","الجزء الثاني يوم الاثنين. اشترك كي لا يفوتك.")],True),
]
P2=[
 S(dict(man=True,coat="man",woman="stand"),[("Nora did not listen.","لم تستمع نورا إلى النصيحة."),
   ("The next Friday, she sat beside him again.","وفي الجمعة التالية جلست بجانبه مرة أخرى."),
   ("He did not remember her. She told him her shift had just ended.","لم يتذكرها. قالت له إن مناوبتها انتهت للتو.")],True),
 S(dict(man=True,coat="man",woman="sit",child=True),[("So he told her about his daughter.","فأخذ يحدثها عن ابنته."),
   ("How she counted the carriages out loud, and always got to nine.","كيف كانت تعد العربات بصوت عالٍ، وتصل دائمًا إلى تسع.")]),
 S(dict(man=True,coat="man",woman="sit",candy=True),[("One Friday, Nora brought a paper bag of lemon sweets.","وفي إحدى الجمع أحضرت نورا كيس حلوى بالليمون."),
   ("He stared at them for a long time.","حدّق فيها طويلًا."),
   ("Those are her favourite, he whispered. How did you know?","وهمس: هذه حلواها المفضلة. كيف عرفتِ؟"),
   ("Nora said it was a lucky guess.","قالت نورا إنه مجرد تخمين.")],True),
 S(dict(man=True,coat="man",woman="sit",sky="rain"),[("Autumn came, and then the rain.","جاء الخريف، ثم المطر."),
   ("Some Fridays he forgot his hat. Some Fridays he forgot the way home.","في بعض الجمع نسي قبعته، وفي بعضها نسي طريق العودة."),
   ("But he never forgot the raincoat.","لكنه لم ينسَ معطف المطر أبدًا.")]),
 S(dict(man=True,coat="man",woman="sit",sky="rain",train="arrive"),[("You are very kind, he told her.","قال لها: أنتِ طيبة جدًا."),
   ("I hope my girl grows up to be just like you.","أتمنى أن تصبح ابنتي مثلك حين تكبر."),
   ("Nora turned her face to the rails, so he would not see it.","أدارت نورا وجهها نحو القضبان كي لا يراه.")],True),
 S(dict(man=True,coat="man",woman="sit",sky="night"),[("Then, one evening in December, his hands began to shake.","وفي مساء من ديسمبر بدأت يداه ترتجفان."),
   ("If she does not come next week, he said, I do not think I will remember to wait.","قال: إن لم تأتِ الأسبوع القادم، لا أظنني سأتذكر أن أنتظرها.")],True),
 S(dict(man=True,coat="man",woman="sit",sky="night"),[("The final part arrives on Monday. Subscribe to see how it ends.","الجزء الأخير يوم الاثنين. اشترك لتعرف النهاية.")],True),
]
P3=[
 S(dict(man=True,coat="woman",woman="sit",sky="rain"),[("The next Friday, he gave Nora the raincoat to hold.","في الجمعة التالية أعطى نورا المعطف لتمسكه."),
   ("It was the first time he had ever let it go.","كانت أول مرة يتركه من يده.")],True),
 S(dict(tag=True),[("Inside the collar, a name was stitched in red thread.","داخل الياقة اسم مطرّز بخيط أحمر."),
   ("Nora.","نورا."),
   ("She did not need to read it. She had worn that coat.","لم تكن بحاجة لقراءته، فقد ارتدت هذا المعطف من قبل.")],True),
 S(dict(man=True,coat="woman",woman="sit",sky="rain"),[("She had not taken the job by chance.","لم تأخذ هذه الوظيفة بالصدفة."),
   ("The care home had told her that every Friday, her father walked to the station.","أخبرتها دار الرعاية أن أباها يمشي إلى المحطة كل جمعة."),
   ("So for one year, she met him for the first time, every single week.","وطوال سنة كاملة، كانت تتعرف عليه من جديد كل أسبوع.")],True),
 S(dict(man=True,coat="woman",woman="sit",train="arrive"),[("The five fifteen pulled in. She took his hand.","دخل قطار الخامسة والربع، فأمسكت بيده."),
   ("Dad, she said. I am home.","قالت: أبي، لقد عدت إلى البيت.")],True),
 S(dict(man=True,coat="woman",woman="sit",child=True),[("He looked at her for a long moment. Then he gently shook his head.","نظر إليها طويلًا، ثم هز رأسه بلطف."),
   ("No, love. My Nora is only little.","قال: لا يا عزيزتي. نورا ابنتي ما زالت صغيرة."),
   ("Keep the coat. If you see her, tell her I waited.","احتفظي بالمعطف، وإن رأيتِها فأخبريها أنني انتظرتها.")],True),
 S(dict(man=False,coat="bench",woman="stand",sky="morning"),[("He died in his sleep on Wednesday.","مات يوم الأربعاء وهو نائم."),
   ("On Friday, the bench was empty.","ويوم الجمعة كان المقعد خاليًا.")]),
 S(dict(note=["The girl at the station","has my daughter's eyes.","If it is you, Nora:","some Fridays, I knew."]),
   [("Later, she found a note in the pocket, written on one of his clear days.","ثم وجدت في جيب المعطف ورقة كتبها في أحد أيام صفاء ذهنه."),
   ("The girl at the station has my daughter's eyes.","الفتاة التي في المحطة لها عينا ابنتي."),
   ("If it is you, Nora: some Fridays, I knew.","إن كنتِ أنتِ يا نورا: في بعض الجمع، كنت أعرف.")],True),
]
PARTS=[("s01-train-part1",1,"الأول","THE 5:15",P1,dict(man=True,coat="man"),["كان ينتظر","ابنته"],"قطار لا يأتي أبدًا"),
       ("s02-train-part2",2,"الثاني","LEMON SWEETS",P2,dict(man=True,coat="man",woman="sit",sky="rain"),["كيف","عرفتِ؟"],"كيف عرفت حلوى ابنته؟"),
       ("s03-train-part3",3,"الأخير","THE NAME",P3,dict(man=True,coat="woman",woman="sit",sky="night"),["الاسم في","المعطف"],"الاسم المطرز في المعطف")]
here=os.path.dirname(os.path.abspath(__file__))
for eid,n,ar,head,scenes,thumb,tl,st in PARTS:
    for s in scenes: s["head"]=f"{head}  ·  PART {n} OF 3"
    json.dump(dict(id=eid,story=True,title=f"قطار الخامسة والربع | الجزء {ar} | قصة حزينة مترجمة",short_title=st,
        description=f"قطار الخامسة والربع، الجزء {ar} من ٣. قصة خيالية قصيرة بصوت إنجليزي وترجمة عربية.\nThe 5:15, part {n} of 3. An original short story with Arabic subtitles.",
        tags=["قصة حزينة","قصص مترجمة","قصة قصيرة","نهاية غير متوقعة","sad story","short story"],sources=[],
        thumb=dict(art=thumb,lines=tl),scenes=scenes),
        open(os.path.join(here,eid+".json"),"w"),ensure_ascii=False,indent=1)

# Owner asked for the rest of the story in one video: parts 2 and 3 joined, without the "next part" call.
a=json.load(open(os.path.join(here,"s02-train-part2.json"))); b=json.load(open(os.path.join(here,"s03-train-part3.json")))
scenes=a["scenes"][:-1]+b["scenes"]
for s in scenes: s["head"]="THE 5:15  ·  THE ENDING"
for s in b["scenes"]: s["short"]=False      # the Short must not give the ending away
b.update(id="s02-train-ending",title="قطار الخامسة والربع | النهاية كاملة | قصة حزينة مترجمة",short_title="كيف عرفت حلوى ابنته؟",
    description="قطار الخامسة والربع: تكملة القصة حتى النهاية. قصة خيالية قصيرة بصوت إنجليزي وترجمة عربية.\nThe 5:15, the ending. An original short story with Arabic subtitles.",scenes=scenes)
json.dump(b,open(os.path.join(here,"s02-train-ending.json"),"w"),ensure_ascii=False,indent=1)
for x in ("s02-train-part2","s03-train-part3"): os.remove(os.path.join(here,x+".json"))
