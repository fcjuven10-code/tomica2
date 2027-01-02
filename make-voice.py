# VOICEVOXで、お勉強アプリの声を作る。GitHubの自動処理から実行する
# 声を変えたいときは、下の SPEAKER_NAME だけ書きかえて、もう一度「こえを作る」を実行する
# （例: 雨晴はう / 春日部つむぎ / もち子さん(cv 明日葉よもぎ) / 冥鳴ひまり / 四国めたん / 波音リツ / 櫻歌ミコ）
import json, os, subprocess, time, urllib.parse, urllib.request

BASE = os.environ.get("VOICEVOX", "http://127.0.0.1:50021")
SPEAKER_NAME = os.environ.get("SPEAKER_NAME", "もち子")
STYLE_NAME = "ノーマル"

def call(path, data=None):
    req = urllib.request.Request(BASE + path, data=data, method="GET" if data is None else "POST",
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read()

def pick_speaker():
    try:
        for sp in json.loads(call("/speakers")):
            if SPEAKER_NAME in sp["name"]:
                for st in sp["styles"]:
                    if st["name"] == STYLE_NAME:
                        return st["id"], sp["name"]
                return sp["styles"][0]["id"], sp["name"]
    except Exception as e:
        print("speakers error", e)
    print("声が見つからないので 春日部つむぎ にします"); SPEAKER_NAME = "春日部つむぎ"
    return 8, "春日部つむぎ"

PHRASES = {
    "q_which": "どれかな？", "q_count": "いくつ、あるかな？", "q_read": "これは、なんて、よむのかな？",
    "right": "せいかい！ すごいね！", "oops": "おしい！ もういちど！", "dig_done": "ぜんぶ、みつけたよ！",
    "thanks": "ありがとう！ おいしいよ！", "game_end": "おつかれさま！ よくがんばったね！", "treat": "おやつ、ゲット！",
    "nazotte": "赤い四角から、なぞってね。", "retry": "もう一度。赤い四角から、書いてね。",
    "cont": "続きを書こう。", "again": "赤い四角から、もう一度。",
    "get": "ダイヤ、ゲット！", "first": "はじめての文字！ ダイヤ、二個！", "ten": "十個、集まったよ！",
    "named": "名前が、書けたね！", "goal": "今日の目標、達成！ すごい！",
}
for i, n in enumerate(["ダイヤ", "ほのお", "こおり", "かみなり", "葉っぱ", "虹"]):
    PHRASES[f"sword{i}"] = f"{n}の剣が、できた！"

# くるまアプリ(kuruma.html)の声
PHRASES.update({
    "k_police": "パトカー",
    "k_fire": "しょうぼうしゃ",
    "k_ambulance": "きゅうきゅうしゃ",
    "k_bus": "バス",
    "k_shovel": "ショベルカー",
    "k_garbage": "ごみしゅうしゅうしゃ",
    "k_taxi": "タクシー",
    "k_mixer": "ミキサーしゃ",
    "k_plane": "ひこうき",
    "k_heli": "ヘリコプター",
    "k_pig": "ぶた",
    "k_frog": "かえる",
    "k_rabbit": "うさぎ",
    "k_monkey": "さる",
    "k_car_mode": "くるま",
    "k_animal_mode": "どうぶつ",
    "k_go": "しゅっぱつ！",
    "k_stop": "とまれ！",
    "k_dog_cry": "わんわん！",
    "k_cat_cry": "にゃーにゃー！",
    "k_cow_cry": "もーもー！",
    "k_pig_cry": "ぶひぶひ！",
    "k_frog_cry": "けろけろ！",
    "k_elephant_cry": "ぱおーん！",
    "k_lion_cry": "がおー！",
    "k_rabbit_cry": "ぴょんぴょん！",
    "k_monkey_cry": "うっきー！",
    "k_panda_cry": "むしゃむしゃ",
    "k_q_sound": "このおとは、だれかな？",
    "k_q_shadow": "かげは、どれかな？",
    "k_right_2": "やったね！",
    "k_right_3": "すごいね！",
    "k_right_4": "よくできました！",
    "k_clear": "ぜんぶ できたね！ シールを あげるよ！",
    "k_sticker": "シールゲット！",
    "k_home": "なにして あそぶ？",
    "k_g_play": "あそぶ！",
    "k_g_find": "さがそう！",
    "k_g_sound": "おとあて！",
    "k_g_shadow": "かげさがし！",
    "k_g_book": "シールちょう！",
    "k_q_count": "いくつかな？",
    "k_g_count": "かぞえよう！",
    "k_g_color": "いろさがし！",
    "k_n1": "いち！",
    "k_n2": "に！",
    "k_n3": "さん！",
    "k_c_red": "あか！",
    "k_c_blue": "あお！",
    "k_c_yellow": "きいろ！",
    "k_c_green": "みどり！",
    "k_c_orange": "おれんじ！",
    "k_c_pink": "ぴんく！",
})

PHRASES.update({
    "k_ev_touch": "さわってみてね！",
    "k_evg_shogatsu": "おしょうがつだよ！",
    "k_ev_shogatsu_daruma": "だるま！",
    "k_ev_shogatsu_kagami": "かがみもち！",
    "k_ev_shogatsu_tako": "たこ！",
    "k_evg_fuyu": "ふゆだよ！",
    "k_ev_fuyu_snowman": "ゆきだるま！",
    "k_ev_fuyu_snow": "ゆき！",
    "k_ev_fuyu_mikan": "みかん！",
    "k_evg_setsubun": "せつぶんだよ！",
    "k_ev_setsubun_akaoni": "あかおに！",
    "k_ev_setsubun_aooni": "あおおに！",
    "k_ev_setsubun_mame": "まめ！",
    "k_evg_hina": "ひなまつりだよ！",
    "k_ev_hina_odairi": "おだいりさま！",
    "k_ev_hina_ohina": "おひなさま！",
    "k_ev_hina_hishi": "ひしもち！",
    "k_evg_sakura": "おはなみだよ！",
    "k_ev_sakura_sakura": "さくら！",
    "k_ev_sakura_dango": "おだんご！",
    "k_ev_sakura_chou": "ちょうちょ！",
    "k_evg_kodomo": "こどものひだよ！",
    "k_ev_kodomo_akagoi": "あかい こいのぼり！",
    "k_ev_kodomo_aogoi": "あおい こいのぼり！",
    "k_ev_kodomo_kabuto": "かぶと！",
    "k_evg_tsuyu": "あめのひだよ！",
    "k_ev_tsuyu_katatsumuri": "かたつむり！",
    "k_ev_tsuyu_ajisai": "あじさい！",
    "k_ev_tsuyu_teruteru": "てるてるぼうず！",
    "k_evg_tanabata": "たなばただよ！",
    "k_ev_tanabata_sasa": "ささ！",
    "k_ev_tanabata_hoshi": "ほし！",
    "k_ev_tanabata_tanzaku": "たんざく！",
    "k_evg_natsu": "なつだよ！",
    "k_ev_natsu_hanabi": "はなび！",
    "k_ev_natsu_suika": "すいか！",
    "k_ev_natsu_kingyo": "きんぎょ！",
    "k_evg_tsuki": "おつきみだよ！",
    "k_ev_tsuki_tsuki": "おつきさま！",
    "k_ev_tsuki_usagi": "うさぎ！",
    "k_ev_tsuki_dango": "おだんご！",
    "k_evg_aki": "あきだよ！",
    "k_ev_aki_momiji": "もみじ！",
    "k_ev_aki_donguri": "どんぐり！",
    "k_ev_aki_kinoko": "きのこ！",
    "k_evg_halloween": "はろうぃんだよ！",
    "k_ev_halloween_kabocha": "かぼちゃ！",
    "k_ev_halloween_obake": "おばけ！",
    "k_ev_halloween_koumori": "こうもり！",
    "k_evg_xmas": "くりすますだよ！",
    "k_ev_xmas_tree": "くりすます つりー！",
    "k_ev_xmas_present": "ぷれぜんと！",
    "k_ev_xmas_snowman": "ゆきだるま！",
})

PHRASES.update({
    "k_gt_go": "ごみしゅうしゅうしゃ！",
    "k_gt_start": "ごみしゅうしゅうしゃ しゅっぱつ！",
    "k_gt_tap": "ごみを タップしてね！",
    "k_gt_poi": "ぽいっ！",
    "k_gt_btn": "ぼたんを おしてね！",
    "k_gt_close": "しまるよ！ ぎゅーっ！",
    "k_gt_next": "つぎの おうちへ しゅっぱつ！",
    "k_gt_gas": "あくせるを ふんで すすもう！",
    "k_gt_red": "あかしんごう！ とまろう！",
    "k_gt_green": "あおに なったよ！ しゅっぱつ！",
    "k_gt_thx": "ありがとう！",
})

PHRASES.update({
    "k_train_mode": "でんしゃ",
    "k_tr_kodomo": "こどもの くにせん",
    "k_tr_den": "でんえんとしせん",
    "k_tr_yoko": "よこはません",
    "k_tr_shin": "しんかんせん",
    "k_st_enter": "えきに いこう！",
    "k_st_start": "えきに ついたよ！",
    "k_st_in_tr_kodomo": "まもなく さんばんせんに こどもの くにせん こどもの くにゆきが まいります。",
    "k_st_in_tr_den": "まもなく いちばんせんに でんえんとしせん しぶやゆきが まいります。",
    "k_st_in_tr_yoko": "まもなく にばんせんに よこはません はちおうじゆきが まいります。",
    "k_st_in_tr_shin": "まもなく よんばんせんに のぞみ しんおおさかゆきが まいります。",
    "k_st_warn": "あぶないですから きいろい せんの うしろまで おさがりください。",
    "k_st_open": "どあが ひらきます。ごちゅういください。",
    "k_st_tap": "しゅっぱつの ぼたんを おしてね！",
    "k_st_close": "どあが しまります。ごちゅういください。",
    "k_st_go": "しゅっぱつ しんこう！",
    "k_st_bye": "いってらっしゃい！",
})

PHRASES.update({
    "k_rd_start": "この でんしゃは こどもの くにゆきです。つぎは おんだ、おんだです。",
    "k_rd_soon1": "まもなく おんだ、おんだです。",
    "k_rd_next": "つぎは しゅうてん、こどもの くに、こどもの くにです。",
    "k_rd_soon2": "まもなく しゅうてん、こどもの くに、こどもの くにです。",
    "k_rd_end": "ごじょうしゃ ありがとうございました。",
})

STN = {"nagatsuta":"ながつた","onda":"おんだ","kodomo":"こどもの くに","futako":"ふたこたまがわ","mizo":"みぞのくち","tamapura":"たまぷらーざ","azamino":"あざみの","aobadai":"あおばだい","tooka":"とおかいちば","nakayama":"なかやま","kozukue":"こづくえ","shinyoko":"しんよこはま","shinagawa":"しながわ","nagoya":"なごや","kyoto":"きょうと","shinosaka":"しんおおさか"}
for _i, _n in STN.items():
    PHRASES["k_dg_soon_" + _i] = "まもなく %s、%sです。" % (_n, _n)
    PHRASES["k_dg_next_" + _i] = "つぎは %s、%sです。" % (_n, _n)
    PHRASES["k_dg_arr_" + _i] = "%s、%sです。" % (_n, _n)
PHRASES.update({
    "k_dg_go": "でんしゃで ごー！",
    "k_dg_go_start": "でんしゃで ごー！",
    "k_dg_press": "みどりの ぼたんを おして すすもう！",
    "k_dg_brake": "あかい ぶれーきを おしてね！",
    "k_dg_perfect": "ぴったり！ すごいね！",
    "k_dg_good": "じょうず！ とまれたね！",
    "k_dg_close": "おしい！ つぎは ぴったり とまろうね！",
    "k_dg_more": "もうすこし すすんでね！",
    "k_dg_emg": "あぶない！ ぶれーき！",
})

PHRASES.update({
    "k_dg_xing": "ふみきりだよ！ きてきを ならそう！",
    "k_dg_xok": "ぷあーん！ いいね！",
    "k_dg_lim": "すぴーど だしすぎ！ ちからを さげてね！",
    "k_dg_limok": "せいげんそくどを まもれたね！",
    "k_dg_door": "どあの ぼたんを おしてね！",
    "k_dg_board": "みんな のったよ！ どあを しめてね！",
    "k_dg_wait": "まだ のってる ひとが いるよ！",
    "k_dg_lv_go": "ればーを てまえに ひいて すすもう！",
    "k_dg_lv_stop": "ればーを おくに おして ぶれーき！",
    "k_dg_dest_tr_kodomo": "この でんしゃは こどもの くにせん、こどもの くにゆきです。",
    "k_dg_dest_tr_den": "この でんしゃは でんえんとしせん、しぶやゆきです。",
    "k_dg_dest_tr_yoko": "この でんしゃは よこはません、はちおうじゆきです。",
    "k_dg_dest_tr_shin": "この でんしゃは のぞみ、しんおおさかゆきです。",
})

KANA = "あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをんがぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽ"
READ = {c: c for c in KANA}
READ.update({"は": "ハ", "へ": "ヘ", "を": "お", "っ": "小さい、つ", "ゃ": "小さい、や", "ゅ": "小さい、ゆ", "ょ": "小さい、よ"})
HIRA2KATA = {c: chr(ord(c) + 96) for c in "あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをんがぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽ"}
for h, k in HIRA2KATA.items():
    READ[k] = READ[h]
READ.update({"ヲ": "お", "ヴ": "ブ", "ッ": "小さい、つ", "ャ": "小さい、や", "ュ": "小さい、ゆ", "ョ": "小さい、よ",
             "ァ": "小さい、あ", "ィ": "小さい、い", "ゥ": "小さい、う", "ェ": "小さい、え", "ォ": "小さい、お", "ー": "のばす ぼう"})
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

KWORDS = ("ア アイス,イ イルカ,ウ ウサギ,エ エビ,オ オレンジ,カ カメ,キ キリン,ク クジラ,ケ ケーキ,コ コアラ,サ サル,シ シマウマ,ス スイカ,セ セーター,ソ ソーセージ,"
          "タ タコ,チ チーズ,ツ ツリー,テ テント,ト トマト,ナ ナス,ニ ニワトリ,ヌ ヌードル,ネ ネクタイ,ノ ノート,ハ ハンバーガー,ヒ ヒヨコ,フ フォーク,ヘ ヘリコプター,ホ ホテル,"
          "マ マスク,ミ ミルク,ム ムシ,メ メロン,モ モモ,ヤ ヤギ,ユ ユニコーン,ヨ ヨット,ラ ライオン,リ リンゴ,ル ルビー,レ レモン,ロ ロボット,ワ ワニ")
clips = dict(PHRASES)
clips.update({f"c_{ord(c):x}": t for c, t in READ.items()})
clips.update({f"w_{ord(s.split()[0]):x}": s.split()[1] for s in WORDS.split(",")})
clips.update({f"w_{ord(s.split()[0]):x}": s.split()[1] for s in KWORDS.split(",")})

for _ in range(120):  # エンジンの起動を待つ
    try:
        call("/version"); break
    except Exception:
        time.sleep(3)

SPEAKER, SPEAKER_LABEL = pick_speaker()
print("speaker", SPEAKER, SPEAKER_LABEL, flush=True)
os.makedirs("voice", exist_ok=True)
for n, (key, text) in enumerate(sorted(clips.items()), 1):
    q = json.loads(call(f"/audio_query?speaker={SPEAKER}&text={urllib.parse.quote(text)}", b""))
    q.update(speedScale=0.95, intonationScale=0.95, pitchScale=0.0, prePhonemeLength=0.1, postPhonemeLength=0.2)
    wav = call(f"/synthesis?speaker={SPEAKER}", json.dumps(q).encode())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "pipe:0", "-ac", "1", "-b:a", "64k", f"voice/{key}.mp3"], input=wav, check=True)
    print(n, "/", len(clips), key, text, flush=True)
with open("voice/info.json", "w") as f:
    json.dump({"credit": "VOICEVOX:" + SPEAKER_LABEL}, f, ensure_ascii=False)
with open("voice/list.json", "w") as f:
    json.dump(sorted(clips), f)
