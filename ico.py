import io
from PIL import Image
# 导入 resvg_py 替代 cairosvg
import resvg_py

# 1. 定义图标的 SVG 矢量代码
svg_code = """
<svg viewBox="0 0 256 256" xmlns="http://www.w3.org/2000/svg">
    <defs>
        <linearGradient id="bgGradient" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#ffffff"/>
            <stop offset="100%" stop-color="#e8f5f5"/>
        </linearGradient>
        <linearGradient id="cyanFill" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#18c8b8" stop-opacity="0.2"/>
            <stop offset="100%" stop-color="#18c8b8" stop-opacity="0"/>
        </linearGradient>
        <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
            <feGaussianBlur stdDeviation="3" result="blur" />
            <feMerge>
                <feMergeNode in="blur" />
                <feMergeNode in="SourceGraphic" />
            </feMerge>
        </filter>
    </defs>
    <!-- 图标外框背景 -->
    <rect x="4" y="4" width="248" height="248" rx="56" fill="url(#bgGradient)" stroke="#e0e0e0" stroke-width="2"/>
    <rect x="20" y="20" width="216" height="216" rx="40" fill="#ffffff" opacity="0.6"/>
    <!-- 青色波形 (下方) -->
    <g>
        <path d="M 30 160 C 50 140, 80 140, 105 160 C 130 180, 150 120, 175 120 C 195 120, 210 155, 226 145 L 226 220 L 30 220 Z" fill="url(#cyanFill)"/>
        <path d="M 30 160 C 50 140, 80 140, 105 160 C 130 180, 150 120, 175 120 C 195 120, 210 155, 226 145" fill="none" stroke="#18c8b8" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
    </g>
    <!-- 红色波形 (上方) -->
    <g filter="url(#glow)">
        <path d="M 30 115 C 50 90, 80 95, 105 115 C 130 140, 150 65, 175 65 C 195 65, 210 115, 226 105" fill="none" stroke="#ff4b4b" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
    </g>
    <!-- 底部灰色分割线与滑块点 -->
    <g>
        <line x1="30" y1="185" x2="226" y2="185" stroke="#b0b0b0" stroke-width="2" stroke-linecap="round"/>
        <circle cx="128" cy="185" r="4" fill="#88929d"/>
        <circle cx="128" cy="205" r="2.5" fill="#88929d" opacity="0.3"/>
    </g>
</svg>
"""

def generate_ico(output_filename="app_icon.ico", size=512):
    print("正在渲染 SVG 矢量图...")
    
    # 2. 使用 resvg_py 将 SVG 渲染为 PNG 字节流
    # 返回的是一个 list[int]，需要转成 bytes
    png_bytes_list = resvg_py.svg_to_bytes(svg_string=svg_code, width=size, height=size)
    png_data = io.BytesIO(bytes(png_bytes_list))
    
    # 3. 使用 Pillow 打开内存中的 PNG 数据
    img = Image.open(png_data)
    
    # 4. 定义 ICO 需要包含的所有尺寸
    icon_sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    
    print(f"正在生成包含 {len(icon_sizes)} 种尺寸的 ICO 文件...")
    
    # 5. 保存为 .ico 格式
    img.save(output_filename, format='ICO', sizes=icon_sizes)
    
    print(f"🎉 成功！图标已保存为: {output_filename}")

if __name__ == "__main__":
    generate_ico()