import json, os
P="https://www.pilkington.com/en/global/about/education/the-float-process/the-float-process-step-by-step"
def S(head,visual,say,short=False): return dict(head=head,visual=visual,say=say,short=short)
eps=[
dict(id="v01-float-glass",title="How Window Glass Gets So Flat: It Floats on Liquid Metal",short_title="Your window was floated on molten metal",
 description="Flat glass is formed by floating it on molten tin. See why that works, how thickness is controlled, and why the ribbon must cool slowly.",
 tags=["float glass","how glass is made","manufacturing","pilkington process","engineering"],
 sources=["Pilkington, The Float Process step by step: "+P,"IEEE Spectrum, How plate glass is made: https://spectrum.ieee.org/float-glass/how-plate-glass-is-made","Guardian Glass, How glass is made: https://www.guardianglass.com/us/en/why-glass/understand-glass/how-glass-is-made","Wikipedia, Float glass: https://en.wikipedia.org/wiki/Float_glass"],
 thumb=dict(visual="thumb_glass",lines=["FLOATED","ON LIQUID","METAL"]),
 scenes=[
 S("Flat without grinding","glass_question","Look through a good window and the world does not wobble. You might assume someone polished that sheet until it was flat. In the float process, nobody does. The secret is a long bath of liquid metal.",True),
 S("1. Melt the recipe","glass_batch","It starts with silica sand, mixed with soda ash, limestone, dolomite, and recycled broken glass, which the industry calls cullet. The mix goes into a furnace at about 1,500 °C. The furnace never really stops: raw material goes in at one end while molten glass leaves the other."),
 S("2. Pour it onto tin","glass_float","At around 1,100 °C, the glass flows out of the furnace and onto a bath of molten tin. It does not sink or mix in. Glass is much less dense than tin, so it floats. Gravity pulls its top surface level, and the tin below gives it a smooth, level bottom surface.",True),
 S("Why tin?","glass_tin","Tin is unusually well suited to the job. It melts at only 232 °C, but does not boil until roughly 2,600 °C. So it stays liquid across the whole forming range. The bath is kept under nitrogen and hydrogen, because oxygen would attack the hot tin.",True),
 S("3. Control the thickness","glass_thickness","Left alone, the molten glass settles at about 6.8 millimetres thick. That is where gravity and surface tension balance. Rollers above the tin, called top rollers, grip the edges of the ribbon. To make thinner glass, they help stretch it while the line runs faster. They are also used to control thickness and width when a heavier sheet is needed."),
 S("4. Cool it slowly","glass_lehr","The ribbon leaves the tin at about 600 °C, now solid enough to be lifted onto rollers. But if the surface cooled much faster than the middle, stress would be locked inside. So it travels through a long oven called a lehr, which lowers the temperature gradually. This is annealing."),
 S("5. Inspect and cut","glass_cut","Automated scanners then check the moving ribbon for bubbles and grains of unmelted material. Cutters can be steered around the flaws, so less good glass is wasted. The whole line can be nearly half a kilometre long, and it runs day and night for years."),
 S("The idea worth keeping","glass_float","The process was developed by Alastair Pilkington and colleagues in Britain during the 1950s. Its lesson applies well beyond glass. Instead of correcting a defect after making it, they chose a process where the flat shape forms by itself."),
 ]),
dict(id="v02-aluminium-can",title="How a Flat Sheet Becomes a Drinks Can With No Side Seam",short_title="This wall is thinner than paper",
 description="Cupping, wall ironing, coating, necking and seaming: the engineering that turns thin aluminium sheet into a two-piece can.",
 tags=["aluminium can","how it is made","manufacturing","deep drawing","wall ironing"],
 sources=["ASME, The Comeback of the Aluminum Can, Part 2: https://www.asme.org/topics-resources/content/comeback-aluminum-can-part-2","US Patent 10,807,140, drawing and wall ironing of aluminium containers: https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10807140"],
 thumb=dict(visual="thumb_can",lines=["THINNER","THAN","PAPER"]),
 scenes=[
 S("No seam down the side","can_question","Pick up a drinks can and look for the seam down its side. There isn't one. The body and the base are a single piece of metal, and that piece started out flat.",True),
 S("1. Make a cup","can_cup","A coil of aluminium alloy sheet, about a quarter of a millimetre thick, feeds into a press called a cupper. It cuts out discs and pushes each one into a shallow cup, roughly 88 millimetres across. At this stage it looks more like a tuna tin than a drinks can."),
 S("2. Stretch the wall","can_iron","Next comes the bodymaker. A punch first redraws the cup to a narrower diameter. Then it drives it through a series of rings, each slightly tighter than the last. The rings squeeze the wall, making it thinner and longer. This is called wall ironing. The base is not ironed, so it stays close to the original thickness.",True),
 S("How thin is it?","can_wall","The American Society of Mechanical Engineers gives a figure of about 75 microns for the finished wall. That is thinner than a typical sheet of office paper. The metal is put where it is needed: more in the base, which must resist pressure, and very little in the wall.",True),
 S("3. Trim, clean and coat","can_finish","The top edge comes out uneven, so it is trimmed to a precise height. The can is washed to remove lubricants, then printed on the outside. A protective coating is sprayed inside, so the drink does not sit against bare metal. Ovens cure the ink and the coating."),
 S("4. Narrow the neck","can_neck","Now the top is squeezed inward, in a stage called necking. Forcing it all at once would wrinkle or crush such a thin wall, so it is done in many small steps. The example described by ASME uses eleven. A narrower top takes a smaller lid, which saves metal on every single can."),
 S("5. Seal it","can_seam","The can leaves the factory open, with a small flange around the rim. At the drinks plant it is filled, a lid is placed on top, and the two edges are folded together and pressed tight. That double seam makes an airtight joint without any welding."),
 S("Why it matters","can_question","When a factory makes billions of something, a saving too small to see becomes enormous. The can is a lesson in design for manufacturing: put material only where it does work."),
 ]),
dict(id="v03-bottleneck",title="Why Making One Machine Faster Can Change Nothing",short_title="Faster machine. Zero extra output.",
 description="A worked factory example of bottlenecks, takt time and the five focusing steps of the Theory of Constraints.",
 tags=["bottleneck","theory of constraints","takt time","industrial engineering","lean manufacturing"],
 sources=["Lean Enterprise Institute, Theory of Constraints and Lean Thinking: https://lean.org/?p=11550","LeanProduction, Theory of Constraints: https://leanproduction.com/theory-of-constraints","Eliyahu M. Goldratt and Jeff Cox, The Goal (1984)"],
 thumb=dict(visual="thumb_bn",lines=["FASTER","MACHINE?","NO GAIN"]),
 scenes=[
 S("A small factory","bn_intro","Picture a workshop with four steps in a row: cut, drill, paint, and pack. The numbers here are invented to make the arithmetic easy. Cutting takes 40 seconds per part, drilling 55, painting 90, and packing 45. Parts are piling up in front of the painter.",True),
 S("What sets the output?","bn_math","Assume every step handles one part at a time, and nothing breaks. However quick the other three are, finished parts can only leave as fast as painting allows. One part every 90 seconds is 40 parts an hour. Painting is the bottleneck."),
 S("The expensive mistake","bn_wrong","Now suppose the owner buys a faster cutting machine, taking cutting from 40 seconds down to 30. The cutting station looks brilliant. The factory still makes 40 parts an hour. All the new machine can do is build a queue faster.",True),
 S("Improve the constraint","bn_fix","Suppose the same money instead brings painting down from 90 seconds to 60. Output jumps from 40 parts an hour to 60. That is 50 percent more from the whole factory, by changing one station.",True),
 S("The bottleneck moves","bn_move","Keep going and something changes. If painting reaches 50 seconds, it is no longer the slowest step. Drilling, at 55 seconds, now sets the pace, at about 65 parts an hour. Any further money spent on painting adds nothing until drilling improves."),
 S("Compare with demand","bn_takt","Faster is not automatically better. Takt time tells you how fast you need to be. Divide the available working time by what customers want. With seven and a half hours and demand for 450 parts, you need one every 60 seconds. Making parts faster than customers buy them just fills shelves."),
 S("Five steps","bn_steps","Eliyahu Goldratt turned this logic into the Theory of Constraints. Identify the constraint. Exploit it, so it never sits idle. Subordinate everything else to its pace. Elevate it by adding capacity. Then repeat, because the constraint has probably moved."),
 S("Try it yourself","bn_math","Real lines have breakdowns and variation, so measure before you act. But start with one question, at work or at home. Where is the queue? The step behind that queue is a good place to look first."),
 ]),
]
here=os.path.dirname(os.path.abspath(__file__))
for e in eps: json.dump(e,open(os.path.join(here,e["id"]+".json"),"w"),indent=1)
