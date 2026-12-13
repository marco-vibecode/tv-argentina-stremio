"""Genera un addon estático de Stremio con canales argentinos OFICIALES y gratis.
Solo señales que emiten los propios canales (YouTube oficial o su CDN)."""
import json, os, sys

OUT = sys.argv[1]
YT = "https://yt3.googleusercontent.com/"
CH = [
    # id, nombre, catálogo, handle de YouTube, logo, url HLS oficial (opcional)
    ("tn", "TN Todo Noticias", "noticias", "todonoticias", "OL0n5KS1Yw3200B8OhLyq6Qa_g-aNGhJcuhNQJ2Ym3Ykan1Bptx1_yJrClMlMedhLR_W4cvoOw", None),
    ("c5n", "C5N", "noticias", "c5n", "7QkaSvA_Ij8ZALF9ls3xJowyTIuXIi19wQQAj4pHkEaZ--6gDEJ8Heu6ywfUKPD6cuG20W1L7I0", None),
    ("a24", "A24", "noticias", "A24com", "77_qrFDUHw1VsCLcxQARuavMIcDxWLC82ng2BLPVC_ZT7cwRI0u1oueNPeqxbBKXpJ6GRkGo", None),
    ("canal26", "Canal 26", "noticias", "canal26", "iwy544rQZtfKaTCTqIFUSov8vJk3usPK8bqGzR-JdQwSBEBJiGIacr3v7L3t8w9Xq7Ny6E5z",
     "https://stream-gtlc.telecentro.net.ar/hls/canal26hls/main.m3u8"),
    ("cronica", "Crónica TV", "noticias", "cronicatv", "EGyrGJo_3mJxohmZxkP0Ksma9r1J1fU1ORZkGkwJkGJKRyeu6aHTD_Zi-4AodbD0hLRnTzoCWA", None),
    ("elnueve", "El Nueve", "noticias", "elnueve", "NvbzRmJuyeZp7HJC8Gly8pqzVSY36wdvhWmb0KQ36idjR-PJfoQpA13GgkWFvZ-Nd8_6xlwVFA", None),
    ("tvpublica", "TV Pública", "deportes", "tvpublicaarg", "51HCGj-SrCnFt1Env4PcvjaBucDVHqS5jvxkQ_Dme7BIGLF7wwOptcFat67s7CqpbwcHNEAnrg", None),
    ("deportv", "DeporTV", "deportes", "deportvoficial", "30Am-cJYA77XlIlNxfwiLHRHu_sww30bteXefzDry6tKJ-C0HfnOCdfXF15swWfeLtBs1FtF-g", None),
    ("fifaplus", "FIFA+ (español)", "deportes", None, None,
     "https://6c849fb3.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/TEctbXhfRklGQVBsdXNTcGFuaXNoLTFfSExT/playlist.m3u8"),
]
CATS = {"noticias": "Argentina · Noticias en vivo", "deportes": "Argentina · Deportes en vivo"}


def w(path, obj):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        json.dump(obj, f, ensure_ascii=False)


def logo(c):
    return YT + c[4] + "=s400" if c[4] else "https://upload.wikimedia.org/wikipedia/commons/thumb/a/aa/FIFA_logo_without_slogan.svg/320px-FIFA_logo_without_slogan.svg.png"


w("manifest.json", {
    "id": "ar.envivo.oficial", "version": "1.0.0",
    "name": "TV Argentina en vivo",
    "description": "Noticias y deportes argentinos en vivo, solo señales oficiales y gratuitas.",
    "resources": ["catalog", "meta", "stream"], "types": ["tv"], "idPrefixes": ["artv_"],
    "catalogs": [{"type": "tv", "id": f"artv-{k}", "name": v} for k, v in CATS.items()],
    "behaviorHints": {"configurable": False},
})
for k in CATS:
    metas = [{"id": "artv_" + c[0], "type": "tv", "name": c[1], "poster": logo(c), "posterShape": "square"}
             for c in CH if c[2] == k]
    w(f"catalog/tv/artv-{k}.json", {"metas": metas})
for c in CH:
    cid = "artv_" + c[0]
    w(f"meta/tv/{cid}.json", {"meta": {"id": cid, "type": "tv", "name": c[1], "poster": logo(c),
                                         "posterShape": "square", "logo": logo(c), "background": logo(c),
                                         "description": f"{c[1]} en vivo (señal oficial)."}})
    streams = []
    if c[5]:
        streams.append({"name": "En vivo", "title": f"{c[1]} · señal oficial (HLS)", "url": c[5]})
    if c[3]:
        streams.append({"name": "YouTube", "title": f"{c[1]} · en vivo en YouTube (oficial)",
                        "externalUrl": f"https://www.youtube.com/@{c[3]}/live"})
    w(f"stream/tv/{cid}.json", {"streams": streams})
print("ok", OUT)
