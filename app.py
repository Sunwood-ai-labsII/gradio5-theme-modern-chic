import gradio as gr
from theme import create_modern_chic_theme
import random
from typing import List, Dict, Tuple

# Modern Chicカラーパレット
PALETTE_COLORS = {
    "カラー-1": {"name": "ローズピンク", "rgb": "#D971A1", "r": 216, "g": 112, "b": 161},
    "カラー-2": {"name": "オーシャンブルー", "rgb": "#3B82BF", "r": 59, "g": 129, "b": 191},
    "カラー-3": {"name": "ミッドナイトブルー", "rgb": "#074973", "r": 6, "g": 73, "b": 114},
    "カラー-4": {"name": "ディープネイビー", "rgb": "#073040", "r": 7, "g": 47, "b": 63},
    "カラー-5": {"name": "ソフトベージュ", "rgb": "#F2D9D0", "r": 242, "g": 217, "b": 208}
}

# カラー特性データ
COLOR_PROPERTIES = {
    "カラー-1": {
        "mood": "エネルギッシュ・創造的",
        "personality": "表現力豊かで情熱的",
        "usage": "アクセントカラーとして効果的",
        "energy": 85
    },
    "カラー-2": {
        "mood": "知的・信頼感",
        "personality": "冷静で論理的",
        "usage": "メインカラーとして安定感を演出",
        "energy": 70
    },
    "カラー-3": {
        "mood": "深遠・プロフェッショナル",
        "personality": "内省的で思慮深い",
        "usage": "背景色として深みを与える",
        "energy": 60
    },
    "カラー-4": {
        "mood": "威厳・安定感",
        "personality": "責任感が強く信頼できる",
        "usage": "テキストカラーとして可読性を重視",
        "energy": 45
    },
    "カラー-5": {
        "mood": "優雅・穏やか",
        "personality": "温和で包容力がある",
        "usage": "ベースカラーとして調和を演出",
        "energy": 30
    }
}

def generate_color_palette():
    """カラーパレットの表示用HTMLを生成"""
    html = "<div style='display: flex; gap: 15px; margin: 20px 0; justify-content: center; flex-wrap: wrap;'>"
    for color_id, color_info in PALETTE_COLORS.items():
        properties = COLOR_PROPERTIES[color_id]
        html += f"""
        <div style='text-align: center; background: white; padding: 15px; border-radius: 12px; 
                    box-shadow: 0 4px 12px rgba(0,0,0,0.1); min-width: 140px;'>
            <div style='width: 80px; height: 80px; background-color: {color_info["rgb"]}; 
                        border-radius: 50%; margin: 0 auto 10px; border: 4px solid #fff; 
                        box-shadow: 0 4px 8px rgba(0,0,0,0.2);'></div>
            <div style='font-size: 14px; color: #073040; font-weight: bold; margin-bottom: 4px;'>
                {color_info["name"]}
            </div>
            <div style='font-size: 11px; color: #074973; margin-bottom: 6px;'>
                {color_info["rgb"]}
            </div>
            <div style='font-size: 10px; color: #3B82BF; font-style: italic;'>
                {properties["mood"]}
            </div>
        </div>
        """
    html += "</div>"
    return html

def generate_interactive_color_map():
    """インタラクティブなカラーマップを生成"""
    html = """
    <div style='background: linear-gradient(135deg, #F2D9D0, #ffffff); padding: 30px; border-radius: 16px; margin: 20px 0;'>
        <h3 style='text-align: center; color: #073040; margin-bottom: 25px;'>🎨 インタラクティブカラーマップ</h3>
        <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px;'>
    """
    
    for color_id, color_info in PALETTE_COLORS.items():
        properties = COLOR_PROPERTIES[color_id]
        html += f"""
        <div style='background: white; border-radius: 12px; padding: 20px; box-shadow: 0 6px 16px rgba(0,0,0,0.1);
                    border-left: 6px solid {color_info["rgb"]}; transition: transform 0.3s ease;'
             onmouseover='this.style.transform="translateY(-5px)"' 
             onmouseout='this.style.transform="translateY(0)"'>
            <div style='display: flex; align-items: center; margin-bottom: 15px;'>
                <div style='width: 40px; height: 40px; background-color: {color_info["rgb"]}; 
                            border-radius: 8px; margin-right: 12px;'></div>
                <div>
                    <div style='font-weight: bold; color: #073040; font-size: 16px;'>
                        {color_info["name"]}
                    </div>
                    <div style='font-size: 12px; color: #074973;'>
                        RGB({color_info["r"]}, {color_info["g"]}, {color_info["b"]})
                    </div>
                </div>
            </div>
            <div style='margin-bottom: 10px;'>
                <div style='font-size: 13px; color: #3B82BF; margin-bottom: 5px;'>
                    💭 {properties["mood"]}
                </div>
                <div style='font-size: 12px; color: #074973; margin-bottom: 5px;'>
                    👤 {properties["personality"]}
                </div>
                <div style='font-size: 12px; color: #D971A1;'>
                    🎯 {properties["usage"]}
                </div>
            </div>
            <div style='background: #F2D9D0; border-radius: 6px; padding: 8px; margin-top: 10px;'>
                <div style='font-size: 11px; color: #073040; margin-bottom: 3px;'>エネルギーレベル</div>
                <div style='background: #ffffff; border-radius: 10px; height: 8px; overflow: hidden;'>
                    <div style='background: {color_info["rgb"]}; height: 100%; width: {properties["energy"]}%; 
                                border-radius: 10px; transition: width 0.5s ease;'></div>
                </div>
                <div style='font-size: 10px; color: #074973; text-align: right; margin-top: 2px;'>
                    {properties["energy"]}%
                </div>
            </div>
        </div>
        """
    
    html += """
        </div>
    </div>
    """
    return html

def generate_color_combination(theme_type: str, color_scheme: str, intensity: float, progress=gr.Progress()):
    """カラー組み合わせを生成する関数"""
    progress(0.2, "テーマ分析中...")
    
    # メインカラーとアクセントカラーを選択
    main_colors = random.sample(list(PALETTE_COLORS.keys()), 2)
    accent_color = random.choice([k for k in PALETTE_COLORS.keys() if k not in main_colors])
    
    progress(0.5, "カラー組み合わせ生成中...")
    
    # 使用用途の例
    usage_examples = [
        "Webサイトのヘッダー", "プレゼンテーション資料", "ブランドロゴ", "インフォグラフィック",
        "モバイルアプリUI", "印刷物デザイン", "SNS投稿", "バナー広告"
    ]
    
    progress(0.8, "組み合わせ完成中...")
    
    # カラー組み合わせ提案を生成
    combination = f"""
🎨 **{theme_type} × {color_scheme}カラーテーマ**

🌈 **メインカラー**
{PALETTE_COLORS[main_colors[0]]['name']} ({PALETTE_COLORS[main_colors[0]]['rgb']})
• {COLOR_PROPERTIES[main_colors[0]]['mood']}
• {COLOR_PROPERTIES[main_colors[0]]['usage']}

🎯 **サブカラー**
{PALETTE_COLORS[main_colors[1]]['name']} ({PALETTE_COLORS[main_colors[1]]['rgb']})
• {COLOR_PROPERTIES[main_colors[1]]['mood']}
• {COLOR_PROPERTIES[main_colors[1]]['usage']}

✨ **アクセントカラー**
{PALETTE_COLORS[accent_color]['name']} ({PALETTE_COLORS[accent_color]['rgb']})
• {COLOR_PROPERTIES[accent_color]['mood']}
• {COLOR_PROPERTIES[accent_color]['usage']}

🎨 **推奨使用比率**
• メインカラー: 60% - 背景や大きな要素に使用
• サブカラー: 30% - セクション分けや中程度の要素に使用
• アクセントカラー: 10% - ボタンやリンクなど重要な要素に使用

💡 **活用例**
• {random.choice(usage_examples)}
• {random.choice(usage_examples)}
• {random.choice(usage_examples)}

🌟 **デザインのポイント**
• {theme_type}テーマに最適化された配色
• {color_scheme}の色彩理論に基づく調和
• カラー強度{intensity:.1f}で{('パステル調' if intensity < 0.6 else '標準的' if intensity < 0.9 else '鮮やか')}な印象
"""
    
    progress(1.0, "完了！")
    
    return combination, generate_color_combination_html(main_colors + [accent_color])

def generate_color_combination_html(selected_colors: List[str]):
    """選択されたカラーコンビネーションのHTMLを生成"""
    html = "<div style='display: flex; gap: 15px; justify-content: center; margin: 20px 0; padding: 20px; background: #fff; border-radius: 12px;'>"
    for color_id in selected_colors:
        color_info = PALETTE_COLORS[color_id]
        html += f"""
        <div style='text-align: center;'>
            <div style='width: 80px; height: 80px; background-color: {color_info["rgb"]}; 
                        border-radius: 12px; margin-bottom: 8px; border: 3px solid #fff; 
                        box-shadow: 0 4px 8px rgba(0,0,0,0.15);'></div>
            <div style='font-size: 14px; color: #073040; font-weight: bold; margin-bottom: 2px;'>{color_info["name"]}</div>
            <div style='font-size: 12px; color: #074973;'>{color_info["rgb"]}</div>
        </div>
        """
    html += "</div>"
    return html

def analyze_color_harmony(color1: str, color2: str):
    """2色の調和性を分析"""
    if not color1 or not color2:
        return "カラーを選択してください。"
    
    color1_info = PALETTE_COLORS.get(color1)
    color2_info = PALETTE_COLORS.get(color2)
    
    if not color1_info or not color2_info:
        return "有効なカラーを選択してください。"
    
    # 簡単な調和性分析
    harmony_tips = [
        f"{color1_info['name']}と{color2_info['name']}の組み合わせは調和の取れた美しい配色です。",
        f"この配色は{random.choice(['Webデザイン', 'グラフィックデザイン', 'プレゼンテーション', 'ブランディング'])}に最適です。",
        f"{random.choice(['モダン', 'エレガント', 'プロフェッショナル', 'クリエイティブ'])}な印象を与える組み合わせです。",
        f"アクセントカラーには{random.choice([c['name'] for c in PALETTE_COLORS.values()])}を加えると更に効果的です。"
    ]
    
    return "\n".join([f"• {tip}" for tip in harmony_tips[:3]])

def get_color_temperature(color_id: str):
    """カラーの温度感を取得"""
    warm_colors = ["カラー-1", "カラー-5"]  # ピンク、ベージュ
    cool_colors = ["カラー-2", "カラー-3", "カラー-4"]  # ブルー系
    
    if color_id in warm_colors:
        return "暖色系", "🔥"
    else:
        return "寒色系", "❄️"

def create_color_mood_board(selected_colors: List[str]):
    """選択されたカラーのムードボードを作成"""
    if not selected_colors:
        return "カラーを選択してください。"
    
    html = "<div style='background: white; padding: 25px; border-radius: 16px; margin: 15px 0;'>"
    html += "<h4 style='text-align: center; color: #073040; margin-bottom: 20px;'>🎨 カラームードボード</h4>"
    
    # カラーサークル表示
    html += "<div style='display: flex; justify-content: center; margin-bottom: 20px;'>"
    for i, color_id in enumerate(selected_colors):
        color_info = PALETTE_COLORS[color_id]
        size = 100 - (i * 15)  # サイズを段階的に小さく
        html += f"""
        <div style='width: {size}px; height: {size}px; background-color: {color_info["rgb"]}; 
                    border-radius: 50%; margin: 0 -10px; border: 3px solid white; 
                    box-shadow: 0 4px 12px rgba(0,0,0,0.2); z-index: {len(selected_colors)-i};
                    position: relative;'></div>
        """
    html += "</div>"
    
    # カラー詳細情報
    html += "<div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 15px;'>"
    for color_id in selected_colors:
        color_info = PALETTE_COLORS[color_id]
        properties = COLOR_PROPERTIES[color_id]
        temp, temp_icon = get_color_temperature(color_id)
        
        html += f"""
        <div style='text-align: center; padding: 15px; background: #F2D9D0; border-radius: 10px;'>
            <div style='font-weight: bold; color: #073040; margin-bottom: 8px;'>
                {color_info["name"]}
            </div>
            <div style='font-size: 12px; color: #074973; margin-bottom: 5px;'>
                {temp_icon} {temp}
            </div>
            <div style='font-size: 11px; color: #3B82BF;'>
                {properties["mood"]}
            </div>
        </div>
        """
    html += "</div></div>"
    
    return html

# Gradioインターフェースの作成
def create_interface():
    """Gradioインターフェースを作成する関数"""
    theme = create_modern_chic_theme()
    
    with gr.Blocks(theme=theme, title="Modern Chic - カラーパレットデモアプリ") as demo:
        # ヘッダー
        gr.HTML(f"""
        <div style='text-align: center; margin-bottom: 2rem; padding: 2rem; 
                    background: linear-gradient(135deg, #D971A1 0%, #3B82BF 50%, #F2D9D0 100%); 
                    color: #073040; border-radius: 12px;'>
            <h1 style='font-size: 3rem; margin-bottom: 0.5rem; text-shadow: 1px 1px 2px rgba(255,255,255,0.3);'>
                🎨 Modern Chic
            </h1>
            <p style='font-size: 1.2rem; opacity: 0.9;'>
                カラーパレットの魅力を体験するデモアプリケーション
            </p>
        </div>
        """)
        
        # カラーパレット表示
        gr.HTML("<h3 style='text-align: center; color: #073040; margin: 20px 0;'>🎨 Modern Chicカラーパレット</h3>")
        gr.HTML(generate_color_palette())
        
        # インタラクティブカラーマップ
        gr.HTML(generate_interactive_color_map())
        
        # タブ形式でコンテンツを整理
        with gr.Tabs():
            with gr.TabItem("🎨 カラー組み合わせ", elem_id="combination_tab"):
                with gr.Row():
                    with gr.Column(scale=1):
                        gr.Markdown("### 🎨 カラー設定")
                        
                        theme_type = gr.Dropdown(
                            label="🎯 テーマタイプ",
                            choices=["モダン", "エレガント", "ミニマル", "ボールド", "ナチュラル", "プロフェッショナル"],
                            value="モダン"
                        )
                        
                        color_scheme = gr.Dropdown(
                            label="🎨 配色スキーム",
                            choices=["モノクロマティック", "アナロガス", "コンプリメンタリー", "トライアディック", "テトラディック"],
                            value="アナロガス"
                        )
                        
                        # カラー選択スライダー
                        gr.Markdown("### 🌈 カラー調整")
                        color_intensity = gr.Slider(
                            minimum=0.3,
                            maximum=1.0,
                            value=0.8,
                            step=0.1,
                            label="カラー強度",
                            info="低い値でパステル調、高い値で鮮やか"
                        )
                        
                        brightness = gr.Slider(
                            minimum=0.5,
                            maximum=1.5,
                            value=1.0,
                            step=0.1,
                            label="明度調整",
                            info="カラーの明るさを調整"
                        )
                        
                        # 複数選択チェックボックス
                        preferred_colors = gr.CheckboxGroup(
                            label="🎨 使用するカラー（複数選択可）",
                            choices=[f"{info['name']} ({color_id})" for color_id, info in PALETTE_COLORS.items()],
                            value=[f"{PALETTE_COLORS['カラー-1']['name']} (カラー-1)"]
                        )
                        
                        generate_btn = gr.Button(
                            "🎨 カラー組み合わせ生成", 
                            variant="primary", 
                            size="lg"
                        )
                    
                    with gr.Column(scale=1):
                        gr.Markdown("### 🎨 カラー組み合わせ結果")
                        
                        combination_result = gr.Textbox(
                            label="💫 生成されたカラー組み合わせ",
                            lines=20,
                            show_copy_button=True
                        )
                        
                        color_combination = gr.HTML(
                            label="🎨 ビジュアルプレビュー"
                        )
            
            with gr.TabItem("🔍 カラー分析", elem_id="analysis_tab"):
                with gr.Row():
                    with gr.Column(scale=1):
                        gr.Markdown("### 🎨 カラーハーモニー分析")
                        
                        color1 = gr.Dropdown(
                            label="カラー1",
                            choices=list(PALETTE_COLORS.keys()),
                            value="カラー-1"
                        )
                        
                        color2 = gr.Dropdown(
                            label="カラー2", 
                            choices=list(PALETTE_COLORS.keys()),
                            value="カラー-2"
                        )
                        
                        analyze_btn = gr.Button("🔍 調和性分析", variant="secondary")
                        
                        # ラジオボタンでカラー選択
                        gr.Markdown("### 🎯 カラー心理分析")
                        selected_color_radio = gr.Radio(
                            label="分析したいカラーを選択",
                            choices=[(f"{info['name']}", color_id) for color_id, info in PALETTE_COLORS.items()],
                            value="カラー-1"
                        )
                        
                        psychology_btn = gr.Button("🧠 心理分析実行", variant="secondary")
                    
                    with gr.Column(scale=1):
                        harmony_result = gr.Textbox(
                            label="🌈 カラーハーモニー分析結果",
                            lines=8,
                            show_copy_button=True
                        )
                        
                        psychology_result = gr.Textbox(
                            label="🧠 カラー心理分析結果",
                            lines=10,
                            show_copy_button=True
                        )
            
            with gr.TabItem("🎨 ムードボード", elem_id="moodboard_tab"):
                with gr.Row():
                    with gr.Column(scale=1):
                        gr.Markdown("### 🖼️ カスタムムードボード作成")
                        
                        # 複数選択でムードボード作成
                        moodboard_colors = gr.CheckboxGroup(
                            label="ムードボードに含めるカラー",
                            choices=list(PALETTE_COLORS.keys()),
                            value=["カラー-1", "カラー-2"]
                        )
                        
                        mood_theme = gr.Dropdown(
                            label="🌟 ムードテーマ",
                            choices=["エレガント", "ナチュラル", "モダン", "ロマンティック", "ミニマル", "ボールド"],
                            value="エレガント"
                        )
                        
                        create_moodboard_btn = gr.Button("🎨 ムードボード作成", variant="primary")
                    
                    with gr.Column(scale=1):
                        moodboard_result = gr.HTML(
                            label="🖼️ ムードボード"
                        )
        
        # イベントハンドラー
        generate_btn.click(
            fn=generate_color_combination,
            inputs=[theme_type, color_scheme, color_intensity],
            outputs=[combination_result, color_combination]
        )
        
        analyze_btn.click(
            fn=analyze_color_harmony,
            inputs=[color1, color2],
            outputs=harmony_result
        )
        
        def analyze_color_psychology(color_id):
            if not color_id:
                return "カラーを選択してください。"
            
            color_info = PALETTE_COLORS[color_id]
            properties = COLOR_PROPERTIES[color_id]
            temp, temp_icon = get_color_temperature(color_id)
            
            result = f"""
🎨 **{color_info['name']} ({color_info['rgb']})** の詳細分析

💭 **ムード・印象**
{properties['mood']}

👤 **パーソナリティ**
{properties['personality']}

🎯 **推奨用途**
{properties['usage']}

🌡️ **カラー温度**
{temp_icon} {temp}

⚡ **エネルギーレベル**
{properties['energy']}% - {"高エネルギー" if properties['energy'] > 70 else "中エネルギー" if properties['energy'] > 50 else "低エネルギー"}

🎨 **デザインでの活用**
• メインカラーとして使用: 全体の60%程度に抑える
• アクセントカラーとして使用: 重要な要素に10%程度
• 組み合わせ推奨カラー: {random.choice([c['name'] for k, c in PALETTE_COLORS.items() if k != color_id])}

💡 **適用例**
• Webサイトのヘッダー背景
• プレゼンテーション資料のアクセント
• ブランドロゴの主要色
• モバイルアプリのUI要素
"""
            return result
        
        psychology_btn.click(
            fn=analyze_color_psychology,
            inputs=selected_color_radio,
            outputs=psychology_result
        )
        
        create_moodboard_btn.click(
            fn=create_color_mood_board,
            inputs=moodboard_colors,
            outputs=moodboard_result
        )
        
        # アコーディオンで追加機能を整理
        with gr.Accordion("🎯 高度な設定", open=False):
            with gr.Row():
                with gr.Column():
                    gr.Markdown("### ⚙️ カラー詳細設定")
                    
                    # 数値入力でRGB値を直接指定
                    custom_r = gr.Number(
                        label="Red (0-255)",
                        value=216,
                        minimum=0,
                        maximum=255
                    )
                    custom_g = gr.Number(
                        label="Green (0-255)", 
                        value=112,
                        minimum=0,
                        maximum=255
                    )
                    custom_b = gr.Number(
                        label="Blue (0-255)",
                        value=161,
                        minimum=0,
                        maximum=255
                    )
                    
                    preview_custom_btn = gr.Button("🎨 カスタムカラープレビュー")
                
                with gr.Column():
                    custom_color_preview = gr.HTML()
                    
                    # ファイルアップロード（将来的に画像からカラー抽出用）
                    gr.Markdown("### 📸 画像からカラー抽出（デモ）")
                    image_upload = gr.File(
                        label="画像をアップロード",
                        file_types=["image"],
                        type="filepath"
                    )
                    
                    extract_colors_btn = gr.Button("🎨 カラー抽出", variant="secondary")
        
        def preview_custom_color(r, g, b):
            if not all(isinstance(x, (int, float)) and 0 <= x <= 255 for x in [r, g, b]):
                return "有効なRGB値を入力してください（0-255）"
            
            hex_color = f"#{int(r):02x}{int(g):02x}{int(b):02x}"
            return f"""
            <div style='text-align: center; padding: 20px;'>
                <div style='width: 100px; height: 100px; background-color: {hex_color}; 
                            border-radius: 50%; margin: 0 auto 15px; border: 4px solid white;
                            box-shadow: 0 4px 12px rgba(0,0,0,0.3);'></div>
                <div style='font-size: 16px; font-weight: bold; color: #073040;'>
                    カスタムカラー
                </div>
                <div style='font-size: 14px; color: #074973; margin-top: 5px;'>
                    {hex_color.upper()}
                </div>
                <div style='font-size: 12px; color: #3B82BF; margin-top: 5px;'>
                    RGB({int(r)}, {int(g)}, {int(b)})
                </div>
            </div>
            """
        
        def extract_colors_demo(image_path):
            if not image_path:
                return "画像をアップロードしてください。"
            
            # デモ用のランダムカラー生成
            extracted_colors = random.sample(list(PALETTE_COLORS.keys()), 3)
            html = "<div style='text-align: center; padding: 20px;'>"
            html += "<h4 style='color: #073040; margin-bottom: 15px;'>抽出されたカラー（デモ）</h4>"
            html += "<div style='display: flex; justify-content: center; gap: 15px;'>"
            
            for color_id in extracted_colors:
                color_info = PALETTE_COLORS[color_id]
                html += f"""
                <div style='text-align: center;'>
                    <div style='width: 60px; height: 60px; background-color: {color_info["rgb"]}; 
                                border-radius: 8px; margin-bottom: 8px;'></div>
                    <div style='font-size: 12px; color: #073040;'>{color_info["name"]}</div>
                </div>
                """
            
            html += "</div></div>"
            return html
        
        preview_custom_btn.click(
            fn=preview_custom_color,
            inputs=[custom_r, custom_g, custom_b],
            outputs=custom_color_preview
        )
        
        extract_colors_btn.click(
            fn=extract_colors_demo,
            inputs=image_upload,
            outputs=custom_color_preview
        )
        
        # 使用方法の説明
        gr.Markdown("---")
        gr.Markdown("### 🎯 使用方法")
        gr.Markdown("1. **スタイル設定**: シーン、季節、好みのスタイルを選択")
        gr.Markdown("2. **コーディネート生成**: AIがあなたにぴったりのコーディネートを提案")
        gr.Markdown("3. **カラーハーモニー**: 2色の組み合わせの調和性を分析")
        gr.Markdown("4. **パーソナライズ**: 提案を参考に自分だけのスタイルを見つけよう")
        
        # 使用方法とカラー情報をアコーディオンで整理
        with gr.Accordion("📚 使用ガイド & カラー情報", open=True):
            with gr.Tabs():
                with gr.TabItem("🎯 使用方法"):
                    gr.Markdown("""
                    ### 🎯 使用方法
                    
                    #### 🎨 コーディネート生成タブ
                    1. **スタイル設定**: シーン、季節、好みのスタイルを選択
                    2. **カラー強度調整**: スライダーでカラーの鮮やかさを調整
                    3. **好みのカラー選択**: 複数のカラーを選択可能
                    4. **コーディネート生成**: AIがあなたにぴったりのコーディネートを提案
                    
                    #### 🔍 カラ���分析タブ
                    1. **カラーハーモニー**: 2色の組み合わせの調和性を分析
                    2. **カラー心理分析**: 各カラーが与える心理的効果を詳細分析
                    
                    #### 🎨 ムードボードタブ
                    1. **カラー選択**: ムードボードに含めたいカラーを複数選択
                    2. **テーマ設定**: ムードのテーマを選択
                    3. **ムー���ボード作成**: ビジュアルなカラーボードを生成
                    
                    #### ⚙️ 高度な設定
                    1. **カスタムカラー**: RGB値を直接指定してオリジナルカラーを作成
                    2. **画像からカラー抽出**: 画像をアップロードしてカラーパレットを抽出（デモ機能）
                    """)
                
                with gr.TabItem("🌈 カラーパレット詳細"):
                    color_detail_html = """
                    <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; margin: 20px 0;'>
                    """
                    
                    for color_id, color_info_dict in PALETTE_COLORS.items():
                        psychology = COLOR_PROPERTIES[color_id]
                        temp, temp_icon = get_color_temperature(color_id)
                        
                        color_detail_html += f"""
                        <div style='background: white; border-radius: 12px; padding: 20px; 
                                    box-shadow: 0 4px 12px rgba(0,0,0,0.1); border-left: 6px solid {color_info_dict["rgb"]};'>
                            <div style='display: flex; align-items: center; margin-bottom: 15px;'>
                                <div style='width: 50px; height: 50px; background-color: {color_info_dict["rgb"]}; 
                                            border-radius: 50%; margin-right: 15px; border: 3px solid white;
                                            box-shadow: 0 2px 8px rgba(0,0,0,0.2);'></div>
                                <div>
                                    <h4 style='margin: 0; color: #073040; font-size: 18px;'>{color_info_dict["name"]}</h4>
                                    <p style='margin: 2px 0; color: #074973; font-size: 14px;'>{color_info_dict["rgb"]}</p>
                                    <p style='margin: 2px 0; color: #3B82BF; font-size: 12px;'>RGB({color_info_dict["r"]}, {color_info_dict["g"]}, {color_info_dict["b"]})</p>
                                </div>
                            </div>
                            
                            <div style='margin-bottom: 10px;'>
                                <div style='font-size: 14px; color: #D971A1; margin-bottom: 5px;'>
                                    💭 <strong>ムード:</strong> {psychology["mood"]}
                                </div>
                                <div style='font-size: 13px; color: #074973; margin-bottom: 5px;'>
                                    👤 <strong>パーソナリティ:</strong> {psychology["personality"]}
                                </div>
                                <div style='font-size: 13px; color: #3B82BF; margin-bottom: 5px;'>
                                    🎯 <strong>推奨用途:</strong> {psychology["usage"]}
                                </div>
                                <div style='font-size: 13px; color: #074973;'>
                                    🌡️ <strong>温度感:</strong> {temp_icon} {temp}
                                </div>
                            </div>
                            
                            <div style='background: #F2D9D0; border-radius: 8px; padding: 10px; margin-top: 10px;'>
                                <div style='font-size: 12px; color: #073040; margin-bottom: 5px;'>
                                    ⚡ エネルギーレベル: {psychology["energy"]}%
                                </div>
                                <div style='background: white; border-radius: 10px; height: 10px; overflow: hidden;'>
                                    <div style='background: {color_info_dict["rgb"]}; height: 100%; width: {psychology["energy"]}%; 
                                                border-radius: 10px; transition: width 0.8s ease;'></div>
                                </div>
                            </div>
                        </div>
                        """
                    
                    color_detail_html += "</div>"
                    gr.HTML(color_detail_html)
                
                with gr.TabItem("🎨 カラー理論"):
                    gr.Markdown("""
                    ### 🎨 カラー理論の基礎
                    
                    #### 🌈 色相環と調和
                    - **補色関係**: 色相環で対極にある色同士（例：ピンクとグリーン）
                    - **類似色**: 色相環で隣接する色同士（例：ブルー系の組み合わせ）
                    - **三角配色**: 色相環を三等分した位置の3色
                    
                    #### 🌡️ 色温度
                    - **暖色系**: 赤、オレンジ、黄色系 - エネルギッシュで親しみやすい
                    - **寒色系**: 青、緑、紫系 - 冷静で知的な印象
                    - **中性色**: ベージュ、グレー系 - バランスが良く合わせやすい
                    
                    #### 💫 ファッションでの活用
                    - **60-30-10ルール**: メイン60%、サブ30%、アクセント10%
                    - **肌色との調和**: パーソナルカラー診断の重要性
                    - **シーンに応じた選択**: TPOを考慮したカラー選択
                    
                    #### 🧠 色彩心理学
                    - **ピンク**: 愛情、優しさ、フェミニンさを表現
                    - **ブルー**: 信頼、安定、知性を表現
                    - **ネイビー**: 権威、品格、プロフェッショナルさを表現
                    - **ベージュ**: 自然、温かさ、安らぎを表現
                    """)
        
        # カラーパレット情報を簡潔に表示
        gr.Markdown("### 🌈 このアプリのカラーパレット")
        palette_summary = "このアプリでは、以下の5色を中心としたModern Chicカラーパレットを使用しています：\n\n"
        for color_id, color_info_dict in PALETTE_COLORS.items():
            palette_summary += f"**{color_info_dict['name']}** ({color_info_dict['rgb']}) - "
            if "ピンク" in color_info_dict['name']:
                palette_summary += "フェミニンで優雅な印象  \n"
            elif "オーシャン" in color_info_dict['name']:
                palette_summary += "知的で洗練された印象  \n"
            elif "ミッドナイト" in color_info_dict['name']:
                palette_summary += "深遠で神秘的な印象  \n"
            elif "ディープ" in color_info_dict['name']:
                palette_summary += "上品で落ち着いた印象  \n"
            elif "ソフト" in color_info_dict['name']:
                palette_summary += "やわらかく温かみのある印象  \n"
        gr.Markdown(palette_summary)
        
        # ファッションテーマの説明
        gr.HTML(f"""
        <div style='text-align: center; margin-top: 2rem; padding: 1.5rem; 
                    background: linear-gradient(45deg, {PALETTE_COLORS['カラー-5']['rgb']}, #ffffff); 
                    border-radius: 12px; border: 2px solid {PALETTE_COLORS['カラー-1']['rgb']};'>
            <h3 style='color: {PALETTE_COLORS['カラー-4']['rgb']}; margin-top: 0;'>✨ Modern Chic Palette Theme</h3>
            <p style='color: {PALETTE_COLORS['カラー-3']['rgb']};'>
                厳選されたModern Chicカラーパレットで、あなたの魅力を最大限に引き出すデザインを提案
            </p>
            <p style='color: {PALETTE_COLORS['カラー-3']['rgb']}; font-size: 0.9rem;'>
                AIが色彩理論に基づいて、シーンや用途に最適なカラーコーディネートをサポートします
            </p>
        </div>
        """)
    
    return demo

def main():
    """メイン関数"""
    print("🎨 Modern Chic - カラーパレットデモアプリ")
    print("=" * 60)
    
    demo = create_interface()
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        debug=True
    )

if __name__ == "__main__":
    main()