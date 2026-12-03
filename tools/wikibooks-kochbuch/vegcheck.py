"""Prüft die Tags „vegan“/„vegetarisch“ anhand der Zutaten.

Die Wikibooks-Kategorien sind nicht immer zuverlässig (z. B. stehen im englischen
„Category:Vegan recipes“ auch Rezepte mit Rindfleisch oder Honig). Eine Zutat zählt nur,
wenn jede ihrer Alternativen („Butter oder Öl“, „Tempeh or ground beef“) tierisch ist.
"""
import re
FLEISCH=re.compile(r"(fleisch(?!tomate)|speck|schinken|wurst|würstchen|hackfleisch|\bhack\b|hähnchen|hühn|huhn\b|hühnchen|pute|truthahn|\brind|schwein|kalb|lamm(?!salat)|hirsch(?!hornsalz)|\breh\b|rehrücken|ente\b|entenbrust|gans|fisch|lachs|thunfisch|forelle|hering|matjes|garnele|krabbe|scampi|sardelle|sardine|anchovis|muschel|tintenfisch|kabeljau|seelachs|zander|gelatine|aspik|leber|kassler|salami|chorizo|knochen|schmalz(?<!butterschmalz)|rindertalg|nierenfett|bacon|chicken|beef|pork|lamb\b|mutton|goat meat|fish|salmon|tuna|shrimp|prawn|anchov|crayfish|crab|lobster|gelatin|\bham\b|sausage|chouri[çc]o|pancetta|prosciutto|turkey|duck|veal|venison|\blard\b|suet|bone broth|meat|oyster sauce|fish sauce|bonito|dashi)",re.I)
AUSNAHME=re.compile(r"(vegetari|vegan|pflanzlich|veggie|meat substitute|smart (?:vegetarian )?bacon|soja-?(?:hack|schnetzel)|seitan|tofu|tempeh or|oder (?:tofu|tempeh)|or (?:tofu|tempeh)|vegetable (?:stock|broth)|gemüsebrühe|fleischtomate|fischsauce \(vegan|mushroom|pilz)",re.I)
TIER=re.compile(r"(\bei\b|\beier|eigelb|eiweiß|eiklar|\begg|honig|honey|butter(?!milch-?ersatz|nut|bohne)|sahne|schmand|crème fraîche|creme fraiche|quark|joghurt|yog(?:h)?urt|käse|kaese|cheese|parmesan|mozzarella|feta|ricotta|\bmilch|\bmilk|cream\b|ghee|paneer|buttermilch|mascarpone)",re.I)
PFL=re.compile(r"(soja|soy|hafer|oat|mandel|almond|kokos|coconut|reis(?:milch|drink)|rice milk|vegan|pflanzlich|plant|margarine|erdnuss|peanut|nussmus|cashew|nut butter|eggplant|veggie|cocoa butter|kakaobutter|shea|butternut|butter bean|lima|apple butter|egg replacer|ei-?ersatz|flax egg|non-dairy|substitute|wasser für die|dairy-free|cream of tartar|ice cream maker|or (?:margarine|oil|vegan)|oder (?:margarine|öl|pflanz))",re.I)
SPLIT=re.compile(r"\s+(?:oder|or|bzw\.?)\s+|\s*/\s*",re.I)
def alle_alternativen(n,bad,ok):
  # zählt nur, wenn JEDE Alternative tierisch ist
  teile=[t for t in SPLIT.split(n) if t.strip()]
  return all(bad.search(t) and not ok.search(t) for t in teile)
def ist_fleisch(n): return alle_alternativen(n,FLEISCH,AUSNAHME)
def ist_tier(n): return alle_alternativen(n,TIER,PFL) or ist_fleisch(n)
def pruefe(r):
  t=r.get('tags',[]); z=[x['name'] for x in r.get('zutaten',[])]
  f=[n for n in z if ist_fleisch(n)]
  if f and ('vegan' in t or 'vegetarisch' in t):
    r['tags']=[x for x in t if x not in ('vegan','vegetarisch')]; return ('fleisch',f[:2])
  a=[n for n in z if ist_tier(n)]
  if a and 'vegan' in t:
    r['tags']=[x for x in t if x!='vegan']; return ('tierisch',a[:2])
