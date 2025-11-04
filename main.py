# 安装Buildozer和必要的依赖
!pip install buildozer

# 安装系统依赖
!sudo apt update
!sudo apt install -y python3-pip build-essential git python3-dev ffmpeg libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev libportmidi-dev libswscale-dev libavformat-dev libavcodec-dev zlib1g-dev
!sudo apt install -y openjdk-11-jdk

# 创建项目目录
!mkdir -p /content/tip_app
%cd /content/tip_app

# 创建main.py文件，将你的代码写入
%%writefile main.py
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
import random

class TipApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.tips = [
            "只要是和你有关的我都会勇敢，因为遇见你。一切就注定，'我只想有一天，你能为我骄傲'。",
            "直言见：'火种不惜不要恨风雨'，宇宙超级无敌大狂欢，'漫天烟花，眼中的他，最灿烂的盛夏'。",
            "顺顺利利", "早点休息", "愿所有烦恼都消失", "我们相遇在什么地方，我就先去那里逛。",
            "梦想成真", "期待下一次见面", "源源生日快乐", "请拿出鼓动风云的勇敢", "流星也为你落下来了",
            "生命自由，爱而无畏", "原地孤芳自赏，不如自由盛放", "迎送春雨秋月复蝉冬雪",
            "只是思念总在某个夜晚迷茫", "爱是我的羽翼，你是我的天使", "奔赴这一场流星","四巡多多见面来郑州",
            "你是一种感觉，写在夏夜晚风里面", "满天繁星，你就是我的那一颗",
            "故事不能停留在这第七章，写下去才知道梦有多长", "我相信未来会有一个你在等我",
            "青春有太多未知的猜测，成长的烦恼算什么", "感谢你给我的光荣，我要对你深深的鞠躬",
            "因为梦想，所以不会失去方向", "我相信爱能证明一切，够真心会超越时间",
            "多的是你不知道的事", "需要你，我是一只鱼", "爱你不是两三天",
            "最美的不是下雨天，是曾与你躲过雨的屋檐", "雨纷纷，旧故里草木深",
            "我顶着大太阳，只想为你撑伞", "我想带你回我的外婆家",
            "我想就这样牵着你的手不放开", "天青色等烟雨，而我在等你",
            "我一路向北，离开有你的季节", "我遇见谁会有怎样的对白",
            "我愿变成童话里你爱的那个天使", "可惜不是你，陪我到最后",
            "如果再见不能红着眼，是否还能红着脸", "我们好像在哪见过你记得吗",
            "夜空中最亮的星，能否听清", "越过山丘，才发现无人等候",
            "我曾经跨过山和大海，也穿过人山人海", "生活不止眼前的苟且，还有诗和远方的田野",
            "和我在成都的街头走一走", "你任何为人称道的美丽，不及我第一次遇见你",
            "我说所有的酒，都不如你", "春风十里不如你", "你在南方的艳阳里大雪纷飞",
            "如果有一天我变得很有钱", "像我这样优秀的人，本该灿烂过一生",
            "一杯敬朝阳，一杯敬月光", "像我这样迷茫的人，像我这样寻找的人",
            "我还是从前那个少年，没有一丝丝改变", "多想和从前一样，牵你温暖手掌",
            "听妈妈的话，别让她受伤", "想快快长大，才能保护她",
            "我害怕鬼，但鬼未伤我分毫", "你浅浅的微笑就像乌梅子酱",
            "你是我唯一想要的了解", "而我已经分不清，你是友情还是错过的爱情",
            "在有眼泪的雨里，哪里都是你", "抱紧你的我比国王富有",
            "我曾将青春翻涌成她", "这一路上走走停停，顺着少年漂流的痕迹",
            "我懵懵懂懂过了一年，这一年似乎没有改变", "这世界有那么多人，多幸运我有个我们",
            "晚风中闪过几帧从前啊", "飞驰中旋转已不见了吗",
            "这世上总会有猝不及防的再见和毫无留恋的散场", "这世上也会有突如其来的遇见和始料未及的欢喜"
        ]
        self.bg_colors = [
            "#FFB65D", "#87CEEB", "#90EE90", "#E6E6FA", "#FFFFE0",
            "#DDA0DD", "#FF7F50", "#FFE4C4", "#7FFFD4", "#FFE4E1",
            "#F0FFF0", "#FFF0F5", "#FDF5E6", "#FFDAB9", "#E0FFFF",
            "#F5F5DC", "#F0E68C", "#D8BFD8", "#FFA07A", "#20B2AA",
            "#DEB887", "#5F9EA0", "#FF69B4", "#BA55D3", "#9370DB",
            "#3CB371", "#B8860B", "#FF8C00", "#9932CC", "#8FBC8F"
        ]
        
    def show_tip(self, dt):
        tip = random.choice(self.tips)
        bg_color = get_color_from_hex(random.choice(self.bg_colors))
        
        # 创建内容布局
        content = BoxLayout(orientation='vertical', padding=10)
        label = Label(
            text=tip, 
            font_size=18,
            text_size=(Window.width * 0.7, None),
            halign='center',
            valign='middle'
        )
        label.bind(texture_size=label.setter('size'))
        content.add_widget(label)
        
        popup = Popup(
            title='温馨提示',
            content=content,
            size_hint=(0.8, 0.5),
            background_color=bg_color,
            auto_dismiss=True,
            title_color=[0, 0, 0, 1],  # 黑色标题
            title_size=20
        )
        popup.open()
        
        # 3秒后自动关闭（加快关闭速度）
        Clock.schedule_once(lambda dt: popup.dismiss(), 3)
    
    def build(self):
        # 每1秒显示一个提示（加快弹窗频率）
        Clock.schedule_interval(self.show_tip, 1)
        
        # 创建一个空的根布局
        root = BoxLayout()
        return root

if __name__ == '__main__':
    TipApp().run()

# 初始化Buildozer
!buildozer init

# 编辑buildozer.spec文件，设置应用信息
!sed -i 's/^title = .*/title = 温馨提示/' buildozer.spec
!sed -i 's/^package.name = .*/package.name = tipapp/' buildozer.spec
!sed -i 's/^package.domain = .*/package.domain = org.example/' buildozer.spec
!sed -i 's/^requirements = .*/requirements = python3,kivy/' buildozer.spec

# 开始构建APK
print("开始构建APK，这可能需要30-60分钟...")
!buildozer -v android debug

print("构建完成！APK文件在/content/tip_app/bin目录中")