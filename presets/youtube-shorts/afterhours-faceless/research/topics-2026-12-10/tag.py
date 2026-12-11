"""Tag the Shorts pool (api/pool_shorts.tsv) with a TOPIC (regex first, manual overrides second) and a FORMAT
(channel/title rules, then overrides). Writes api/pool_tagged.tsv. Re-run after editing OVERRIDES.
Every view/sub number is copied from the saved API JSON (api/v*.json, api/c*.json); nothing is estimated here."""
import csv, json, glob, re, os

HERE = os.path.dirname(os.path.abspath(__file__))
API = os.path.join(HERE, 'api')

subs = {}
for f in glob.glob(os.path.join(API, 'c[0-9][0-9].json')):
    for it in json.load(open(f, encoding='utf-8')).get('items', []):
        st = it.get('statistics', {})
        subs[it['id']] = None if st.get('hiddenSubscriberCount') else int(st.get('subscriberCount', 0))

TOPIC_RULES = [  # (tag, regex) checked on title + tags; primary = first match in this order
    ('off-topic', r'^$'),
    ('tga-goty', r"game awards|\bgoty\b|game of the year|\btga\b|thegameawards|juego del a|jogo do ano|ocarina|zelda|nominat|nominaron|indicaram|lost game of the year|game of the decade"),
    ('snow-winter', r"\bsnow|neige|nieve|\bneve\b|снег|salju|برف|ninsoarea|snowy"),
    ('taiwan-flag-china', r"taiwan|tayvan|대만|台灣|國旗|国旗|깃발|تايوان|中國|中国|\bchina\b|china'|chinese"),
    ('cast-actors', r"voice actor|voice actress|manni|actors behind|reveals herself|typecast|actress|\bactor\b|who plays|who voices|voice of|real lucia|dylan rourke|real faces|recorded 15,000"),
    ('patch-drama', r"downgrade|look worse|peores graficos|mais feio|removes my|deleted gta 6|graphics controversy|still no 60|couldn't stop gta 6 first"),
    ('irl-gift-family', r"gift|surprise|for his brother|because of his teacher"),
    ('real-world', r"reducing irl|irl crime|world safer|repair shop|suspects|biologist|been here irl|lives in gta 6 irl|police"),
    ('news-industry', r"\bpc\b|samsung|china wants|merch|made more money|sales|online will cost|gta 6 online|speedrun rules|social media is lying|nobody is watching|dying|expansions|rockstar news|rockstar cooked|announce|before pc"),
    ('streamer', r"nickeh30|nick eh ?30|agent00|agent voted|agent used|jynxzi|joe bart|ishowspeed|\bspeed\b|speed'|kai cenat|\bkai\b|charlie|moistcritikal|penguinz0|gamerfleet|vanoss|nogla|terroriser|asmongold|xqc|deji|flightreacts|cellbit|alanzoka|rubius|streamer|mythpat|windah|ninja|sketch|ksi\b"),
    ('money-glitch', r"money glitch|money method|unlimited money|infinite.*money|money in loop|soldi in loop|돈복사|כסף|million per min|\$1,000,000 in|money hidden secret glitch|god mode money"),
    ('update-patch', r"update|patch|atualiza|mise à jour|\bmaj\b|обновлен|actualiza|패치|パッチ|first-person mode|downgrade|look worse|peores graficos|mais feio|rain weather fix"),
    ('controversy', r"controversy|woke|exposed|exposing|is lying|the problem with|problema de"),
    ('glitch-other', r"glitch|exploit|duplicate|\bdupe|bike glide|gliding|bug\b"),
    ('theory-story', r"theory|\bending|serial killer|rigged|will we see|secret ending|stays in the bunker|in prison|mandy|\blore\b|what if"),
    ('compare', r" vs\.? |\bvs\b|versus|comparison|then vs now|back then|evolution|compar|real life vs|physics evolution|realista|o una dyson"),
    ('nostalgia', r"goodbye|end of an era|memories|nostalgia|grew up|13 years|years of waiting|flower in a hurricane|\btheme\b|emotion|move on"),
    ('secrets-eggs', r"easter egg|secret|hidden|reference|treasure|legendary|you missed|detail|myster|creepy|stalking|haunted|monster|unkillable|immortal|bunker|loot|stash|sunken|terminator|red hulk|returning|iconic person|niko|franklin|michael|arthur morgan|cj\b|lance vance|recuerdas|torre|jacaré|cocodrilo|liquido"),
    ('tips-guide', r"how to|setting|tips|guide|best way|don't skip|cheat codes|you're using|location|do asap|get the fastest|make money"),
    ('skit-lifestyle', r"gangnam|lipstick|jelly lips|barbie|transform|wife|\bmom\b|mother|madre|parents|brother|hermano|\bdad\b|family|couple|drawing|snack|burrito|craft|choose correct|kpop|comedia|comedy|relatable|childhood|sheru|truco para jugar|addicted|cuando|airsoft|kheluga|kharaab|tenía que|needed to play|want play|men back then|in real life"),
]
DEFAULT_TOPIC = 'gameplay-funny'

FORMAT_BY_CHANNEL = {  # channel title -> format (inferred from channel identity; 'seen' set in OVERRIDES)
    'streamer clip': ['iboclips', 'JBTclips', 'JB4Clips', 'Junko Clipzz', 'ClipMadeHim', 'Vice Cut', 'DarkViperAU Clips',
                      'Moist Charlie Clip', 'Cr1tikally Online', 'JOE CLIPPER', 'UnrealShortx', 'DeltaFN', 'Not The Real Joe B',
                      'MinevidZ', 'Epic_Chip_Gaming', 'Talahon Moderator🎤', 'LorenCortes', 'WhoLetHimStream', 'HighlightHarvester',
                      'Caught On Stream', 'GTA 6 in 30', 'GTAVICLIPZ', 'Stream-Clip-1', 'BestClipzGG', 'Stream Loot', 'CheesedDoge',
                      'BothSidesClips', 'Asmonmaxxing', 'Asmongold Clips', 'Clipsbyoshan', 'Leonida Updates', 'DailyPlug4L', 'Skyftbl',
                      'Speedsta', 'iamdanny', 'Vayce Clips', 'ClipForge', 'Free Roam Wire', 'Suchispeed', 'VIvids', 'Abl Gaming',
                      'iShowChaosClips', 'Remaerts', 'Feed Went Crazy | ', 'Seriescope', 'GTA Rangers', 'babaisan', 'Vice Port Daily',
                      'ClipNationHomeView', 'Patel Dk', 'The Ooga Show', 'Six Star Wanted', 'ChromeTuned', 'HighReel Cuts', 'KLYP',
                      'Pixelhammer', 'PIXEL D', 'COREDAILYS', 'Vice City Vault', 'GTA hangout', 'CrazyGamerz95YT', 'GTA Visceral',
                      'Leonida Storytime', 'ByteBlaze', 'EMPIRE OF THINKING', 'spamzzz', 'GTA Grid', 'horrid'],
    'face-cam take': ['CarterPCs', 'Ben Esherick', 'Stormfall33', 'Forrest Galante', 'Steven He', 'DansGaming', 'Calvin James',
                      'Legendary Drops', 'Garett', 'Himanshu Rana'],
    'news reader': ['Queen City News', 'NBC News', 'IGN'],
    'VO explainer': ['Tio Bit', 'PatchedOut', 'JorRaptor', 'StarXplained', 'No-Life News', 'FlayHQ', 'Reforge Gaming', 'Tiene Explicación',
                     'Wasted HQ', 'LeonidaFM', 'Makeshift Project', 'James Flux', 'ZoneX', 'Reconic', 'Surfshark Academy', 'FTPFLAME',
                     'MrRoflWaffles', 'SpawnPoiint', 'Captain Eggcellent', 'Lost in Vice', 'MrKnowitall', 'Flagrant Gaming',
                     'Julien Chièze', 'Jeux Vidéo Magazin', 'KolBe', 'DarkViperAU'],
    'skit-animation': ['CarbotAnimations', 'South Park Studios', 'AAnana.', 'LadyLunaria', 'MiAnimation🎬 ', 'TheAnimeMen', 'Matt & Justus',
                       'Cheri\'s World', 'jacobweeby', 'Pooper', 'PeachMonkey', 'Capybluh', 'Rossi', 'YERRIKILLERXD', 'Ivan Santonick',
                       'Kabir Singh', 'ORIZOD', 'KVK Airsoft', 'MENAESC1', 'Moving_Taless', '𝐕𝐞𝐧𝐮 ', 'Crazy Tail Show', 'Easy Crafts',
                       'Dilara Glow Lab', 'Miss.Khrystya ', 'RedMur', 'EverythingDolls', 'Tally Mavi', 'cookingWITHfred',
                       'Rudransh Art\'s', 'Jenny USA🇺🇸 ', 'Pulei o Tutorial', 'Scalpo', 'La Historia de Él', 'His Story',
                       'Mu Mu Life Diary', 'Sichuan couple', 'Tushar Dewangan 2.0'],
}
CH2FMT = {ch: fmt for fmt, chs in FORMAT_BY_CHANNEL.items() for ch in chs}

OVERRIDES = {}  # id -> dict(topic=..., fmt=..., fmt_src=..., note=...)
ov_path = os.path.join(HERE, 'overrides.json')
if os.path.exists(ov_path):
    OVERRIDES = json.load(open(ov_path, encoding='utf-8'))

rows = list(csv.DictReader(open(os.path.join(API, 'pool_shorts.tsv'), encoding='utf-8'), delimiter='\t'))
allv = {}
for f in glob.glob(os.path.join(API, 'v[0-9][0-9].json')):
    for it in json.load(open(f, encoding='utf-8')).get('items', []):
        allv[it['id']] = it

out = []
for r in rows:
    it = allv[r['id']]
    text = (r['title'] + ' ' + ' '.join(it['snippet'].get('tags', [])[:12])).lower()
    tmatch = [t for t, rx in TOPIC_RULES[1:] if re.search(rx, text)]
    tmatch_title = [t for t, rx in TOPIC_RULES[1:] if re.search(rx, r['title'].lower())]
    topic = tmatch_title[0] if tmatch_title else (tmatch[0] if tmatch else DEFAULT_TOPIC)
    fmt = CH2FMT.get(r['channel'])
    fmt_src = 'inferred (channel)' if fmt else 'inferred (default)'
    if not fmt:
        fmt = {'skit-lifestyle': 'skit-animation', 'streamer': 'streamer clip'}.get(topic, 'gameplay edit')
    ov = OVERRIDES.get(r['id'], {})
    topic = ov.get('topic', topic)
    fmt = ov.get('fmt', fmt)
    fmt_src = ov.get('fmt_src', fmt_src if 'fmt' not in ov else 'override')
    r.update(topic=topic, all_tags=','.join(dict.fromkeys(tmatch)), fmt=fmt, fmt_src=fmt_src,
             subs=subs.get(r['cid']), note=ov.get('note', ''))
    out.append(r)

cols = ['views', 'published', 'secs', 'id', 'channel', 'cid', 'subs', 'likes', 'comments', 'lang', 'topic', 'all_tags', 'fmt',
        'fmt_src', 'src', 'statfile', 'note', 'title']
with open(os.path.join(API, 'pool_tagged.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('\t'.join(cols) + '\n')
    for r in out:
        fh.write('\t'.join(str(r.get(c, '')) for c in cols) + '\n')
print('tagged', len(out))
