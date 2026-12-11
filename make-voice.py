# VOICEVOX（春日部つむぎ）で、お勉強アプリの声を作る。GitHubの自動処理から実行する
import json, os, subprocess, time, urllib.parse, urllib.request

BASE = os.environ.get("VOICEVOX", "http://127.0.0.1:50021")
SPEAKER = 8  # 春日部つむぎ（ノーマル）

def call(path, data=None):
    req = urllib.request.Request(BASE + path, data=data, method="GET" if data is None else "POST",
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read()

PHRASES = {
    "nazotte": "赤い四角から、なぞってね。", "retry": "もう一度。赤い四角から、書いてね。",
    "cont": "続きを書こう。", "again": "赤い四角から、もう一度。",
    "get": "ダイヤ、ゲット！", "first": "はじめての文字！ ダイヤ、二個！", "ten": "十個、集まったよ！",
    "named": "名前が、書けたね！", "goal": "今日の目標、達成！ すごい！",
}
for i, n in enumerate(["ダイヤ", "ほのお", "こおり", "かみなり", "葉っぱ", "虹"]):
    PHRASES[f"sword{i}"] = f"{n}の剣が、できた！"

KANA = "あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをんがぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽ"
READ = {c: c for c in KANA}
READ.update({"は": "ハ", "へ": "ヘ", "を": "お", "っ": "小さい、つ", "ゃ": "小さい、や", "ゅ": "小さい、ゆ", "ょ": "小さい、よ"})
READ.update(zip("0123456789", ["ゼロ", "いち", "に", "さん", "よん", "ご", "ろく", "なな", "はち", "きゅう"]))
ABC = "エー ビー シー ディー イー エフ ジー エイチ アイ ジェー ケー エル エム エヌ オー ピー キュー アール エス ティー ユー ブイ ダブリュー エックス ワイ ゼット".split()
for i, name in enumerate(ABC):
    READ[chr(65 + i)] = name
    READ[chr(97 + i)] = name
WORDS = ("あ あり,い いぬ,う うし,え えび,お おにぎり,か かめ,き きつね,く くま,け けいと,こ こおり,さ さかな,し しか,す すいか,せ せっけん,そ そら,"
         "た たこ,ち ちょうちょ,つ つき,て て,と とら,な なす,に にんじん,ぬ ぬいぐるみ,ね ねこ,の のこぎり,は はな,ひ ひよこ,ふ ふね,へ へび,ほ ほし,"
         "ま まど,み みかん,む むし,め め,も もも,や やま,ゆ ゆきだるま,よ よる,ら らいおん,り りんご,る るすばん,れ れもん,ろ ろうそく,わ わに,を ほんをよむ,ん ぱんだ,"
         "が がっこう,ぎ ぎゅうにゅう,ぐ ぐんて,げ げんき,ご ごりら,ざ ざりがに,じ じてんしゃ,ず ずぼん,ぜ ぜりー,ぞ ぞう,だ だんご,づ かんづめ,で でんしゃ,ど どんぐり,"
         "ば ばなな,び びすけっと,ぶ ぶどう,べ べる,ぼ ぼうし,ぱ ぱん,ぴ ぴあの,ぷ ぷりん,ぺ ぺんぎん,ぽ ぽすと,っ らっぱ,ゃ しゃしん,ゅ じゅーす,ょ しょうぼうしゃ")

clips = dict(PHRASES)
clips.update({f"c_{ord(c):x}": t for c, t in READ.items()})
clips.update({f"w_{ord(s.split()[0]):x}": s.split()[1] for s in WORDS.split(",")})

for _ in range(120):  # エンジンの起動を待つ
    try:
        call("/version"); break
    except Exception:
        time.sleep(3)

os.makedirs("voice", exist_ok=True)
for n, (key, text) in enumerate(sorted(clips.items()), 1):
    q = json.loads(call(f"/audio_query?speaker={SPEAKER}&text={urllib.parse.quote(text)}", b""))
    q.update(speedScale=0.95, intonationScale=1.2, prePhonemeLength=0.05, postPhonemeLength=0.1)
    wav = call(f"/synthesis?speaker={SPEAKER}", json.dumps(q).encode())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "pipe:0", "-ac", "1", "-b:a", "64k", f"voice/{key}.mp3"], input=wav, check=True)
    print(n, "/", len(clips), key, text, flush=True)
with open("voice/list.json", "w") as f:
    json.dump(sorted(clips), f)
