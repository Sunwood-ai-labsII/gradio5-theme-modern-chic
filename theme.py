import gradio as gr

def create_modern_chic_theme():
    """
    和モダン・ミニマルテーマの作成
    
    カラーパレット:
    - 桜色 (Sakura): #D971A1 - アクセントカラー、控えめに使用
    - 藍色 (Ai): #3B82BF - セカンダリアクセント 
    - 紺色 (Kon): #074973 - メインテキスト
    - 墨色 (Sumi): #073040 - 強調テキスト
    - 和紙色 (Washi): #F2D9D0 - ベース背景
    
    和の美学: 余白の美、控えめな彩度、自然な調和
    """
    return gr.Theme(
        primary_hue="gray",     # ニュートラルベース
        secondary_hue="slate",  # 落ち着いた灰色
        neutral_hue="stone",    # 自然な石色
        text_size="md",
        spacing_size="lg",      # 余白を重視
        radius_size="sm",       # 控えめな角丸
        font=[
            "Noto Sans JP",
            "Hiragino Sans",
            "Yu Gothic",
            "system-ui",
            "sans-serif"
        ],
        font_mono=[
            "Noto Sans Mono CJK JP",
            "SF Mono",
            "Consolas",
            "monospace"
        ]
    ).set(
        # === 背景・ベース ===
        body_background_fill="#FFFFFF",      # 純白背景
        body_text_color="#073040",           # 墨色 - メインテキスト
        
        # === ボタン - ミニマル設計 ===
        # プライマリ - 桜色、控えめに
        button_primary_background_fill="#F8F9FA",
        button_primary_background_fill_hover="#D971A1", 
        button_primary_text_color="#073040",
        button_primary_border_color="#D971A1",
        
        # セカンダリ - 透明感重視
        button_secondary_background_fill="#FFFFFF",
        button_secondary_background_fill_hover="#F2D9D0",
        button_secondary_text_color="#074973",
        button_secondary_border_color="#074973",
        
        # === 入力フィールド - 清潔感 ===
        input_background_fill="#FFFFFF",
        input_border_color="#E5E7EB",        # 薄いグレー
        input_border_color_focus="#D971A1",  # フォーカス時のみ桜色
        
        # === ブロック要素 - 余白重視 ===
        block_background_fill="#FFFFFF",
        block_border_color="#F3F4F6",        # ほぼ見えない境界
        
        # === パネル - 和紙のような質感 ===
        panel_background_fill="#FEFEFE",
        panel_border_color="#F2D9D0",        # 和紙色の境界
        
        # === スライダー - 桜色アクセント ===
        slider_color="#D971A1",
        
        # === エラー・警告 - 控えめに ===
        error_background_fill="#FEF2F2",
        error_border_color="#FECACA",
        error_text_color="#DC2626",
        
        # === 影・エフェクト ===
        shadow_drop="0 1px 3px 0 rgba(0, 0, 0, 0.05)",
        shadow_drop_lg="0 4px 6px -1px rgba(0, 0, 0, 0.05)",
    )
