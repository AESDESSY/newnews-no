import json
# Demo English feed (BBC-style placeholders, NOT live news). Words chosen to hit real Miller headwords.
news=[
 ("World","Deadly storm batters coastline as thousands flee rising water","Emergency crews work through the night as the storm floods low-lying homes."),
 ("World","Historic bridge reopens after years of repair","The river crossing halves travel time between the two districts."),
 ("Business","Gold price hits record high as investors seek safety","Markets turn to the metal amid uncertainty over interest rates."),
 ("Business","Banks report surge in demand for cash before the holidays","Analysts link the rise to seasonal spending and higher costs."),
 ("Science","Astronomers capture rare image of distant stars","The observatory says the data could reshape models of galaxy formation."),
 ("Science","Powerful earthquake triggers fears of a wave","Residents near the coast were urged to move to higher ground."),
 ("UK","Floods force hundreds from their homes in the north","Rivers burst their banks after days of relentless rain."),
 ("World","Ship runs aground in busy shipping lane","Salvage teams are racing to prevent a fuel leak into the sea."),
 ("World","Train derails during heavy snow, no injuries reported","Passengers were given hot food and water during the long delay."),
 ("Health","Doctors perform rare operation on newborn baby","The child is said to be recovering well after hours of surgery."),
 ("World","King delivers address at opening of new cathedral","Thousands gathered outside the church for the ceremony."),
 ("World","Rescuers save dogs trapped by the flood","Volunteers waded through water to reach the stranded animals."),
 ("World","Explosion at factory injures two workers","Investigators say a gas leak was the likely cause of the blast."),
 ("Entertainment","Couple marry on a mountain summit","The wedding was held thousands of metres above sea level."),
 ("World","Snakes found nesting in abandoned building","Experts were called to remove the serpents safely."),
 ("Politics","Court delivers verdict in high-profile case","The judge said the sentence would likely be appealed."),
 ("World","Wildfire spreads as firefighters battle the blaze","The fire has forced evacuations across several villages."),
 ("World","Fisherman pulls rare fish from the river","Scientists say the catch may be a new record for the region."),
 ("Business","Shipping costs climb as fuel prices rise","Logistics firms are rewriting their rates for the new year."),
 ("World","Rescue underway after man reported drowning","Lifeguards pulled the swimmer from rough water near the rocks."),
 ("Science","Rare rainbow photographed after the storm","Meteorologists explain the optics behind the vivid colours."),
 ("World","Ancient gold ring discovered at dig site","Archaeologists believe the artefact dates back a thousand years."),
 ("Politics","Election result overturned amid recount","Officials confirmed the margin was within the legal threshold."),
 ("World","Horse escapes paddock and halts traffic","Police guided the animal back to safety after a brief chase."),
 ("World","Blood donations surge after public appeal","Hospitals report shelves restocked within days of the call."),
 ("World","Lightning strike sets barn ablaze during storm","No one was hurt, but the fire destroyed stored grain."),
]
out=[{"rubric":r,"title":t,"text":x} for (r,t,x) in news]
json.dump(out, open('src/news_en_fallback.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
print("en news items:", len(out))
