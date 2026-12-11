"""Writes overrides.json: manual topic fixes + FORMAT seen on the YouTube thumbnail (Chrome, i.ytimg.com hqdefault, 10 Dec ~21:00 PKT;
a thumbnail is one frame, so 'seen (thumbnail)' = the cover frame only, not the whole Short). Some formats are confirmed by the
API description (noted)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
T = 'seen (thumbnail)'
F = {  # id: (format, source)
 'vr2sUR7CRFk': ('skit-animation', T + ': hand-drawn paper craft'), 'YJTBtI71vVY': ('IRL clip', T + ': fake "Grand Theft India" disc'),
 'adhLnOnI3KY': ('gameplay edit', T), 'ZW0F1MIP3a0': ('gameplay edit', T), 'woIDhjsv4NM': ('gameplay edit', T),
 'bxnfYUMz9bQ': ('skit-animation', T + ': live-action'), '7RaNqRW94x8': ('skit-animation', T + ': live-action magic trend'),
 'HjasMXU62jk': ('skit-animation', T + ': live-action'), 'spA69RIgqiI': ('gameplay edit', T), 'sNT2PiWoN2k': ('IRL clip', T + ': real people, gift reactions'),
 'jxkDy7NYeWI': ('skit-animation', T + ': live-action magic trend'), 'pY2Wukd-rLo': ('gameplay edit', T), 'ZmPibnsCxk8': ('gameplay edit', T + ', unclear'),
 'lUNHS6e6uio': ('skit-animation', T + ': live-action magic trend'), 'GO8Eu2pKO6M': ('gameplay edit', T + ': store interior "THIS GAME IS UNREAL BRO"'),
 '9Ec4jdTNxBA': ('gameplay edit', T + ': face-cam inset'), 'N6fokBGsSic': ('skit-animation', T + ': 3D animation'), 'm6xizM6HdQY': ('gameplay edit', T),
 'ImVFHy910RA': ('skit-animation', T + ': live-action'), 'Eye6ZfjJY6E': ('gameplay edit', T), 'um7jdbKFAnc': ('skit-animation', T + ': live-action beauty'),
 'khW986eldUw': ('gameplay edit', T), 'FY63mXWO3Pg': ('IRL clip', T + ': GTA 6 box held up, surprise'),
 'u6nDxtxO5kg': ('on-camera clip (actor)', T + ' + description: Manni L. Perez talking about typecasting'), 'g8C4MlEa6_M': ('gameplay edit', T),
 'QAd2hMZgJO0': ('gameplay edit', T), '24JY1rEfk78': ('skit-animation', T + ': live-action magic trend'), '18IrLU4QORA': ('skit-animation', T + ': live-action'),
 'adMx5raFywM': ('skit-animation', T + ': live-action magic trend'), 'BN6zXU32q6I': ('gameplay edit', T), 'gDX9FcLVG-Q': ('gameplay edit', T),
 'NAMMbFbjSyQ': ('skit-animation', T + ': live-action'), '4oCAZhs2To8': ('skit-animation', T + ': live-action'), 'H7jkf7d_FRs': ('gameplay edit', T),
 'oPyrEtVYAL0': ('streamer clip', T + ' + description: Joe Bartolozzi reacting'), 'E7BPj8TaqZo': ('skit-animation', T + ': drawn meme'),
 'fQklH2qef4s': ('skit-animation', T + ': live-action'), '2dRHKFFsXtc': ('skit-animation', T + ': doll craft'), 'cmk-9NcSrVk': ('skit-animation', T + ': live-action'),
 'SwKqP43_whU': ('VO explainer', T + ': caption word over gameplay; description reads as narration'), '9ctUWiNnUz8': ('streamer clip', T),
 'ZebmI-S2PQU': ('streamer clip', T), 'vGzacnEnXTk': ('skit-animation', T + ': live-action food'),
 'YsAQjzOXhVM': ('VO explainer', T + ': caption word over gameplay; description reads as narration'), 'R-7vP7FV47w': ('streamer clip', T + ': own stream, face-cam + gameplay'),
 'HlAPoAn0YDU': ('streamer clip', T), 'hDlPxW1vqbo': ('gameplay edit', T), '0muwS2bpfFA': ('skit-animation', T + ': animated; tags say AI voice'),
 'O8eTHqIIHsg': ('streamer clip', T + ': own stream'), 'Uk6hoUa9TZc': ('gameplay edit', T), 'DLRL8VgVS78': ('face-cam take', T),
 'ML3sL2o1bns': ('skit-animation', T + ': animation'), 'iaBLIg-VJ3A': ('face-cam take', 'inferred (channel); thumbnail = before/after-update card'),
 'mB6MVOYWEoE': ('skit-animation', T + ': face on camera; description tags #skit'), 'N0IKsGjPItQ': ('streamer clip', T), '-iFROu-CIcg': ('streamer clip', T),
 'I8eBdpFz1Kk': ('gameplay edit', T), '3zcnh2R8-hI': ('VO explainer', T + ': gameplay'), 'Krkyqpn9hmw': ('streamer clip', T), '4JnnPIbMn5Q': ('gameplay edit', T),
 'RalknyJFbAQ': ('face-cam take', T + ': host at mic + logos'), 'DtLi0DP7JZA': ('face-cam take', T), 'kCUSXIt-JH4': ('face-cam take', T),
 'AY3fNqP4bYk': ('streamer clip', T), 'DGBxSAzQ16k': ('gameplay edit', T), 'VYwLRU1W4hU': ('streamer clip', T), 'eG8ARDfzKLE': ('face-cam take', T),
 '-aMlAek0rlQ': ('text card', T + ': screenshot of a post with before/after images'), 'ioLsPdqw1YA': ('gameplay edit', T + ': meme edit'),
 'BMjz5LQSWcE': ('on-camera clip (actor)', T + ': the actress on camera above gameplay'), 'N5oCdujJtxY': ('gameplay edit', T),
 'zByic2UbstE': ('gameplay edit', T + ': GTA 5 footage'), 'gPJfRJfLbwI': ('face-cam take', T + ': reaction meme'), 'KmeoDLP5Kmc': ('face-cam take', T),
 'D8eZQhfbZlU': ('VO explainer', T), 'oguQtKlH5xQ': ('VO explainer', T + ': gameplay'), 'oamjF5O9p9k': ('VO explainer', T + ': gameplay'),
 'ghYFnoNjcbI': ('gameplay edit', T), 'zoPax-9K4kw': ('on-camera clip (actor)', T + ': the actress on camera'), 'T7vk1F5-FPo': ('gameplay edit', T + ': montage'),
 'ye686pm70oo': ('face-cam take', 'inferred (channel)'), 'kZ9OWQ2ao_A': ('gameplay edit', T), 'DgaCEHli064': ('skit-animation', T + ': meme still'),
 '9_KPzrbWLxs': ('VO explainer', T + ': "42% GONE" over key art'), 'YDhkqGRg5uE': ('face-cam take', T), '38fm4z90Eic': ('gameplay edit', T),
 'ZjdsauyWjXA': ('VO explainer', T + ': patch-notes card'), 'yW96p_fVg_A': ('streamer clip', T), 'yFIpHxnIMNY': ('gameplay edit', T),
 'jC1ectO6j7E': ('news reader', T + ': TV chyron'), 'P9R_gYMk_f4': ('streamer clip', T), 'qD343utlXKo': ('gameplay edit', T + ': face-cam inset'),
 '7uf--ycXG9w': ('streamer clip', T), 'VseczHVtJE4': ('streamer clip', T), 'u2u91MiY2oc': ('VO explainer', T), 'F6s8a2t7it8': ('news reader', T + ': IGN card'),
 'VZuAAXWXeic': ('skit-animation', T + ': meme edit'), 'NX3Q8WExTDE': ('streamer clip', T), 'ru01SlIAbuQ': ('gameplay edit', T),
 'dgVAhRWHdmo': ('streamer clip', T), 'zKBodIS-pNE': ('streamer clip', T), '-KEBu7Voc48': ('VO explainer', 'inferred; thumbnail = hands holding the box'),
 'RIYegTK9gQo': ('VO explainer', T), 'pLZLxjunXrw': ('face-cam take', T), 'R6OIs9jC3hY': ('VO explainer', 'inferred; thumbnail = device photo'),
 'ZU1yDEBhSv8': ('streamer clip', T),
 'DiFSaBH5ASA': ('on-camera clip (actor)', 'description: Manni Perez real-life laugh compared to Lucia'), 'nh_23ldXxkA': ('on-camera clip (actor)', 'description: Manni L. Perez laugh side-by-side with Lucia'),
 'mT04BtTTlO8': ('on-camera clip (actor)', 'description: the Mandy actress Lexie Shoaibi shares her thoughts; source @HasanAbi'), 'MPUq1rLiof0': ('on-camera clip (actor)', 'description: meet Manni L. Perez (on camera not confirmed)'),
}
TOP = {  # id: (topic, note)
 'I8eBdpFz1Kk': ('compare', ''), 'BN6zXU32q6I': ('gameplay-funny', ''), 'oPyrEtVYAL0': ('streamer', 'Joe Bartolozzi (description)'),
 'kWY7OidIIuU': ('gameplay-funny', ''), 'dYmqd-Bkhhk': ('gameplay-funny', ''), 'R-7vP7FV47w': ('gameplay-funny', ''),
 'vGzacnEnXTk': ('skit-lifestyle', ''), 'lbcq3ZzoO5I': ('skit-lifestyle', ''), 'FZbiuhqd_wE': ('skit-lifestyle', ''), '1s7Y5xTm9eo': ('skit-lifestyle', ''),
 'ZcDw9tIoZ-0': ('skit-lifestyle', ''), 'sFbRVqYI3IQ': ('skit-lifestyle', ''), 'DgaCEHli064': ('skit-lifestyle', 'meme'),
 'zByic2UbstE': ('off-topic', 'GTA 5 footage tagged #gta6'), 'Xgc8nOSHCnE': ('nostalgia', 'theme music'), '4JnnPIbMn5Q': ('nostalgia', ''),
 '9_KPzrbWLxs': ('news-industry', 'CoD daily players -42% after GTA 6 (Alinea estimate, per description)'), 'GO8Eu2pKO6M': ('gameplay-funny', 'detail praise'),
 'QAd2hMZgJO0': ('secrets-eggs', ''), 'woIDhjsv4NM': ('gameplay-funny', ''), 'khW986eldUw': ('gameplay-funny', ''),
 '2A7BMuL3qUc': ('streamer', 'Speed car in China'), 'dX_gO8IXscM': ('streamer', 'speedrun feat'),
 'k_QlHprDApc': ('off-topic', 'Crimson Desert'), '5dlLgBkxiic': ('off-topic', 'Wuthering Waves'), 'CDynGLtosHk': ('off-topic', 'Ananta'),
 '_eAVaPZbrq4': ('off-topic', 'Toyota Tacoma, #gta6 tag only'),
 'sNT2PiWoN2k': ('irl-gift-family', ''), 'FY63mXWO3Pg': ('irl-gift-family', ''),
 'u6nDxtxO5kg': ('cast-actors', 'Manni L. Perez on typecasting (description)'), 'mB6MVOYWEoE': ('news-industry', 'skit about "expansions confirmed"'),
 'SwKqP43_whU': ('patch-drama', 'patch removed the phone first-person glitch; fans refuse to update (description)'),
 'YsAQjzOXhVM': ('taiwan-flag-china', 'Taiwan flag on an auto shop; China state media (description)'),
 'iaBLIg-VJ3A': ('patch-drama', 'graphics after update'), '-aMlAek0rlQ': ('patch-drama', 'patch made it look worse'),
 'EVp4osOI8l4': ('gameplay-funny', ''), 'oi_yuPgZgRg': ('compare', ''),
 'nDcyHFTn3G0': ('streamer', 'Travis Scott gift to Kai Cenat'), 'XN1B04GotBY': ('tips-guide', ''), '2s8jbdms-Z0': ('update-patch', ''),
 'N_cJcj1UCzg': ('skit-lifestyle', ''), 'rva2zXiroak': ('news-industry', 'BAFTA longlist'), 'ZOYpTnGYhL0': ('news-industry', 'BAFTA longlist'),
 'Td8kA7KGqxA': ('gameplay-funny', ''), 'ZKDtW0BtfGs': ('news-industry', 'BAFTA longlist'), 'ecTVXuUm3CY': ('news-industry', 'BAFTA longlist'),
 'vr2sUR7CRFk': ('skit-lifestyle', 'paper craft'), 'YJTBtI71vVY': ('skit-lifestyle', 'knock-off disc meme'), 'bxnfYUMz9bQ': ('skit-lifestyle', 'live-action'),
 'N6fokBGsSic': ('skit-lifestyle', '3D animation'),
}
out = {}
for k, (fm, src) in F.items():
    out.setdefault(k, {}).update(fmt=fm, fmt_src=src)
for k, (tp, note) in TOP.items():
    out.setdefault(k, {}).update(topic=tp)
    if note:
        out[k]['note'] = note
json.dump(out, open(os.path.join(HERE, 'overrides.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out))
