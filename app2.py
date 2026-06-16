import streamlit as st
import pandas as pd

# ページ設定
st.set_page_config(page_title="旅行シミュレーター", page_icon="✈️", layout="centered")

# カスタムCSSでデザインを強化
st.markdown("""
    <style>
    /* 全体の背景をグラデーションに */
    .stApp {
        background: linear-gradient(135deg, #e0f7fa 0%, #fffde7 100%);
    }
    /* サイドバーのスタイル */
    [data-testid="stSidebar"] {
        background-color: rgba(255, 255, 255, 0.8);
    }
    /* メトリック（カード形式）の装飾 */
    div[data-testid="stMetric"] {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        border-left: 5px solid #ff4b4b;
    }
    /* ボタンのデザインをカスタマイズ */
    div.stButton > button {
        background-color: #ff4b4b;
        color: white;
        border-radius: 20px;
        border: none;
        padding: 10px 25px;
    }
    div.stButton > button:hover {
        background-color: #ff3333;
        color: white;
    }
    /* タイトルの装飾 */
    h1 { color: #1e88e5; text-shadow: 1px 1px 2px #ccc; }
    </style>
    """, unsafe_allow_html=True)

st.title("🌈 旅行費用シミュレーター ＆ 旅先診断")

# 1. 入力セクション
with st.sidebar:
    st.header("⚙️ 旅行の条件")
    budget = st.number_input("総予算 (円)", min_value=10000, value=100000, step=5000)
    days = st.slider("旅行日数", 1, 14, 3)
    travel_type = st.radio("旅行の種類", ["国内", "海外"])
    st.divider()
    st.info("左側の設定を変えると、右側の診断結果がリアルタイムで更新されます。")

# 2. 計算処理
daily_budget = budget / days

# 3. 診断処理
if travel_type == "国内":
    if daily_budget < 8000:
        recommendation = "日帰り弾丸旅行や近場のキャンプ・グランピング"
        spots = "高尾山、鎌倉、江の島、秩父（西武秩父駅前温泉など）"
        foods = "ご当地ソフトクリーム、地元の食べ歩きグルメ、キャンプ飯"
    elif daily_budget < 15000:
        recommendation = "近隣県の温泉旅館や、都心でのホカンス（ホテルステイ）"
        spots = "箱根、熱海、有馬温泉、横浜みなとみらい"
        foods = "旅館の会席料理、温泉饅頭、ホテルのビュッフェ"
    elif daily_budget < 30000:
        recommendation = "京都・金沢などの歴史ある街並みを巡るスタンダード旅"
        spots = "清水寺、金沢兼六園、ひがし茶屋街、嵐山"
        foods = "京のおばんざい、金沢の海鮮丼、抹茶スイーツ"
    elif daily_budget < 60000:
        recommendation = "北海道や沖縄のハイクラスホテル、または贅沢な懐石料理を楽しむ旅"
        spots = "美ら海水族館、富良野のラベンダー畑、石垣島、ニセコ"
        foods = "石垣牛、ジンギスカン、豪華海鮮盛り合わせ、スープカレー"
    else:
        recommendation = "離島のプライベートヴィラや、豪華寝台列車で行くプレミアムな旅"
        spots = "宮古島のプライベートビーチ、ななつ星in九州、瀬戸内の高級宿"
        foods = "シェフによるプライベートディナー、幻の和牛、最高級の和食"
else:
    if daily_budget < 25000:
        recommendation = "韓国、台湾、上海（LCCを活用した近場のショートトリップ）"
        spots = "ソウル明洞、台北九份、上海の外灘（バンド）"
        foods = "本場のサムギョプサル、小籠包、台湾夜市のB級グルメ"
    elif daily_budget < 50000:
        recommendation = "タイ、ベトナム、マレーシアなどの活気あふれる東南アジア周遊"
        spots = "アンコールワット、ハロン湾、バンコクのワット・アルン"
        foods = "パッタイ、フォー、マレーシアのサテ、トムヤムクン"
    elif daily_budget < 100000:
        recommendation = "ハワイ、グアム、オーストラリア、シンガポールのリゾート"
        spots = "ワイキキビーチ、マリーナベイサンズ、グレートバリアリーフ"
        foods = "パンケーキ、チリクラブ、オージービーフ、アサイーボウル"
    elif daily_budget < 200000:
        recommendation = "フランス、イタリア、イギリスなどのヨーロッパ主要都市巡り"
        spots = "エッフェル塔、コロッセオ、大英博物館、サグラダ・ファミリア"
        foods = "本場のナポリピッツァ、アフタヌーンティー、フレンチのフルコース"
    else:
        recommendation = "モルディブの水上コテージ、南米マチュピチュ、または豪華客船での世界一周"
        spots = "マチュピチュ遺跡、モルディブの海、ナイル川、ガラパゴス諸島"
        foods = "豪華客船の美食、ペルー料理（セビーチェ）、ヴィンテージワイン"

# 4. 結果表示
st.divider()
st.success(f"### ✨ あなたにぴったりの旅行先は...\n## **{recommendation}**")

col_res1, col_res2 = st.columns(2)
with col_res1:
    st.metric("1日あたりの予算", f"{daily_budget:,.0f}円")
with col_res2:
    st.metric("総予算 (入力値)", f"{budget:,.0f}円")

col_spots, col_foods = st.columns(2)
with col_spots:
    st.info("📍 **おすすめの場所**")
    st.write(spots)
with col_foods:
    st.info("🍴 **おすすめのグルメ**")
    st.write(foods)

# おすすめプランに応じた画像を表示
if "北海道" in recommendation and "沖縄" in recommendation:
    col_img1, col_img2 = st.columns(2)
    with col_img1:
        st.image("hkd.jpg", caption="北海道の旅イメージ", use_container_width=True)
    with col_img2:
        st.image("oknw.jpg", caption="沖縄の旅イメージ", use_container_width=True)
elif "北海道" in recommendation:
    st.image("hkd.jpg", caption="北海道の旅イメージ", use_container_width=True)
elif "沖縄" in recommendation:
    st.image("oknw.jpg", caption="沖縄の旅イメージ", use_container_width=True)
elif "キャンプ" in recommendation or "グランピング" in recommendation:
    st.image("grpng.jpg", caption="キャンプ・グランピングの旅イメージ", use_container_width=True)
elif "ホカンス" in recommendation:
    st.image("onsn.jpeg", caption="温泉・ホカンスの旅イメージ", use_container_width=True)
elif "京都" in recommendation and "金沢" in recommendation:
    col_img_k1, col_img_k2 = st.columns(2)
    with col_img_k1:
        st.image("kyut.jpg", caption="京都の旅イメージ", use_container_width=True)
    with col_img_k2:
        st.image("knzw.jpg", caption="金沢の旅イメージ", use_container_width=True)
elif "京都" in recommendation:
    st.image("kyut.jpg", caption="京都の旅イメージ", use_container_width=True)
elif "金沢" in recommendation:
    st.image("knzw.jpg", caption="金沢の旅イメージ", use_container_width=True)
elif "プライベートヴィラ" in recommendation and "寝台列車" in recommendation:
    col_img_v1, col_img_v2 = st.columns(2)
    with col_img_v1:
        st.image("vira.jpg", caption="プライベートヴィラの旅イメージ", use_container_width=True)
    with col_img_v2:
        st.image("train.jpg", caption="寝台列車の旅イメージ", use_container_width=True)
elif "プライベートヴィラ" in recommendation:
    st.image("vira.jpg", caption="プライベートヴィラの旅イメージ", use_container_width=True)
elif "寝台列車" in recommendation:
    st.image("train.jpg", caption="寝台列車の旅イメージ", use_container_width=True)
elif any(word in recommendation for word in ["ハワイ", "グアム", "オーストラリア", "シンガポール"]):
    st.image("hwi.jpg", caption="海外リゾートの旅イメージ", use_container_width=True)
elif "東南アジア" in recommendation:
    st.image("ti.jpg", caption="東南アジアの旅イメージ", use_container_width=True)
elif any(word in recommendation for word in ["韓国", "台湾", "上海"]):
    st.image("knkk.jpg", caption="アジア近郊の旅イメージ", use_container_width=True)
elif "ヨーロッパ" in recommendation:
    st.image("itr.jpg", caption="ヨーロッパの旅イメージ", use_container_width=True)
elif "モルディブ" in recommendation and "マチュピチュ" in recommendation and "豪華客船" in recommendation:
    col_img_m1, col_img_m2, col_img_m3 = st.columns(3)
    with col_img_m1:
        st.image("mrdv.jpg", caption="モルディブの旅イメージ", use_container_width=True)
    with col_img_m2:
        st.image("mty.jpg", caption="マチュピチュの旅イメージ", use_container_width=True)
    with col_img_m3:
        st.image("hn.jpg", caption="豪華客船の旅イメージ", use_container_width=True)
elif "モルディブ" in recommendation and "マチュピチュ" in recommendation:
    col_img_m1, col_img_m2 = st.columns(2)
    with col_img_m1:
        st.image("mrdv.jpg", caption="モルディブの旅イメージ", use_container_width=True)
    with col_img_m2:
        st.image("mty.jpg", caption="マチュピチュの旅イメージ", use_container_width=True)
elif "モルディブ" in recommendation:
    st.image("mrdv.jpg", caption="モルディブの旅イメージ", use_container_width=True)
elif "マチュピチュ" in recommendation:
    st.image("mty.jpg", caption="マチュピチュの旅イメージ", use_container_width=True)
elif "豪華客船" in recommendation:
    st.image("hn.jpg", caption="豪華客船の旅イメージ", use_container_width=True)

# 5. グラフ表示 (予算内訳のシミュレーション)
st.subheader("💰 予算内訳の目安")
breakdown_data = {
    "宿泊費": budget * 0.4,
    "食費": budget * 0.25,
    "交通費": budget * 0.2,
    "観光・雑費": budget * 0.15
}
st.bar_chart(pd.Series(breakdown_data), color="#4b8bff")

# 6. インタラクティブなボタンの追加
st.divider()
if st.button("✨ このプランで決定！"):
    st.balloons()
    st.success("素晴らしい旅行になりますように！荷造りを始めましょう。")

st.caption("※費用はあくまで目安です。実際の価格は予約時期によって変動します。")
