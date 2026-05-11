from flask import Flask, request, jsonify, send_from_directory
import requests
import os
import random

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.dirname(os.path.abspath(__file__))

# 通义千问 API 配置
API_KEY = "sk-2f51f69ae5244808b0dbddb415588a79"
API_URL = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
MODEL = "qwen-turbo"

# 多样化的故事元素
characters = [
    "小兔子", "小猫咪", "小熊", "小松鼠", "小鱼", "小刺猬", 
    "小鸟", "小狐狸", "小熊猫", "小鹿", "小企鹅", "小乌龟",
    "小猴子", "小蜜蜂", "小蝴蝶", "小蜗牛", "小羊", "小狗",
    "小猫头鹰", "小河马", "小海豚", "小浣熊", "小考拉", "小老虎"
]

settings = [
    "森林里", "小河边", "花园里", "星空下", "雪地里", "彩虹旁",
    "云朵上", "魔法森林", "海底世界", "月亮上", "花园小屋", "竹林里",
    "草原上", "山洞里", "大树上", "水晶宫殿", "糖果屋", "玩具王国",
    "蘑菇森林", "星星乐园", "彩虹桥", "蒲公英草地", "樱花树下", "萤火虫森林"
]

themes = [
    "友谊和互助", "勇敢和坚持", "分享和关爱", "善良和宽容",
    "诚实和信任", "感恩和珍惜", "探索和发现", "成长和勇气",
    "团结协作", "助人为乐", "爱护自然", "珍惜友谊",
    "勇敢尝试", "耐心等待", "乐观向上", "尊重他人"
]

plots = [
    "帮助迷路的小伙伴回家",
    "一起寻找丢失的宝贝",
    "准备特别的惊喜礼物",
    "克服小小的困难",
    "发现神奇的新事物",
    "学会新的本领",
    "照顾受伤的朋友",
    "分享美味的食物",
    "一起度过美好的夜晚",
    "寻找梦想中的宝藏",
    "参加森林里的派对",
    "帮助朋友实现愿望",
    "探索神秘的地方",
    "解决有趣的谜题",
    "照顾生病的朋友",
    "一起种植美丽的花朵"
]

# 天气元素
weathers = [
    "阳光明媚的早晨", "细雨绵绵的午后", "微风习习的傍晚",
    "星光闪闪的夜晚", "彩虹出现的时刻", "雪花飘落的日子",
    "月亮圆圆的夜晚", "朝霞满天的清晨", "萤火虫飞舞的夏夜"
]

# 季节元素
seasons = [
    "春天花开的季节", "夏天炎热的时节", "秋天落叶纷飞的日子", "冬天雪花飘飘的时刻"
]

# 时间元素
times = [
    "清晨", "中午", "傍晚", "夜晚", "深夜", "黎明"
]

# 情绪元素
moods = [
    "开心快乐", "温暖感动", "好奇兴奋", "安心平静", "充满希望"
]

# 魔法元素
magics = [
    "会说话的花朵", "会唱歌的小溪", "会发光的石头", "会飞的叶子",
    "会变色的云朵", "会跳舞的星星", "会微笑的月亮", "会讲故事的树"
]

# 礼物元素
gifts = [
    "一颗闪亮的星星", "一朵永不凋谢的花", "一颗甜甜的糖果",
    "一片神奇的羽毛", "一颗温暖的石头", "一片会唱歌的叶子"
]

# 经典童话故事
classic_stories = [
    "白雪公主",
    "小红帽",
    "三只小猪",
    "灰姑娘",
    "睡美人",
    "青蛙王子",
    "丑小鸭",
    "皇帝的新装",
    "卖火柴的小女孩",
    "匹诺曹",
    "阿拉丁神灯",
    "阿里巴巴和四十大盗",
    "拇指姑娘",
    "豌豆公主",
    "长发公主"
]

@app.route('/api/story', methods=['GET'])
def generate_story():
    try:
        # 获取自定义主角列表（支持多种参数格式）
        custom_chars = []
        # 尝试获取 characters[] 格式的参数
        chars_list = request.args.getlist('characters[]')
        if chars_list and chars_list[0]:
            custom_chars = [c.strip() for c in chars_list if c.strip()]
        else:
            # 尝试获取 characters[0], characters[1] 格式的参数
            index = 0
            while True:
                char = request.args.get(f'characters[{index}]')
                if char:
                    custom_chars.append(char.strip())
                    index += 1
                else:
                    break
        
        # 获取用户选择的环境和主题
        custom_setting = request.args.get('setting', '').strip()
        custom_theme = request.args.get('theme', '').strip()
        
        # 随机温度增加多样性
        temperature = random.uniform(0.8, 1.4)
        
        if custom_chars:
            # 使用自定义主角生成故事
            chars_str = '、'.join(custom_chars)
            setting = custom_setting if custom_setting else random.choice(settings)
            theme = custom_theme if custom_theme else random.choice(themes)
            plot = random.choice(plots)
            weather = random.choice(weathers)
            season = random.choice(seasons)
            mood = random.choice(moods)
            magic = random.choice(magics)
            gift = random.choice(gifts)
            
            prompt = f"""请帮我写一个适合3-6岁儿童的睡前故事，要求：
1. 主角是{chars_str}
2. 故事发生在{setting}，时间是{weather}
3. 季节背景：{season}
4. 主题是关于{theme}
5. 情节围绕{plot}展开
6. 故事中要出现一个{magic}
7. 结尾主角收到{gift}作为礼物
8. 整体情绪基调是{mood}的
9. 语言简单，词汇易懂，句子简短
10. 内容温暖、和谐，有美好的结局
11. 没有暴力、血腥、恐怖等负面内容
12. 故事长度大约500字左右，适合5分钟左右的睡前聆听
13. 语气温柔、平静，适合帮助孩子入睡

请直接输出故事内容，不要添加其他说明。"""
        else:
            # 随机决定生成新故事还是经典童话 (30%概率生成经典童话)
            is_classic = random.random() < 0.3
            
            if is_classic:
                # 生成经典童话故事
                classic_title = random.choice(classic_stories)
                prompt = f"""请帮我把经典童话故事《{classic_title}》改编成适合3-6岁儿童的睡前故事版本，要求：
1. 语言简单，词汇易懂，句子简短
2. 内容温暖、和谐，有美好的结局
3. 去除暴力、恐怖等不适合儿童的内容
4. 保持原故事的核心情节和积极寓意
5. 故事长度大约500字左右，适合5分钟左右的睡前聆听
6. 语气温柔、平静，适合帮助孩子入睡

请直接输出故事内容，不要添加其他说明。"""
            else:
                # 生成新故事，使用用户选择或随机选择故事元素
                character = random.choice(characters)
                setting = custom_setting if custom_setting else random.choice(settings)
                theme = custom_theme if custom_theme else random.choice(themes)
                plot = random.choice(plots)
                weather = random.choice(weathers)
                season = random.choice(seasons)
                mood = random.choice(moods)
                magic = random.choice(magics)
                gift = random.choice(gifts)
                
                prompt = f"""请帮我写一个适合3-6岁儿童的睡前故事，要求：
1. 主角是一只可爱的{character}
2. 故事发生在{setting}，时间是{weather}
3. 季节背景：{season}
4. 主题是关于{theme}
5. 情节围绕{plot}展开
6. 故事中要出现一个{magic}
7. 结尾主角收到{gift}作为礼物
8. 整体情绪基调是{mood}的
9. 语言简单，词汇易懂，句子简短
10. 内容温暖、和谐，有美好的结局
11. 没有暴力、血腥、恐怖等负面内容
12. 故事长度大约500字左右，适合5分钟左右的睡前聆听
13. 语气温柔、平静，适合帮助孩子入睡

请直接输出故事内容，不要添加其他说明。"""
        
        # 构建请求数据
        data = {
            "model": MODEL,
            "input": {
                "prompt": prompt
            },
            "parameters": {
                "temperature": temperature,
                "max_tokens": 1000
            }
        }

        # 设置请求头
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {API_KEY}"
        }

        # 调用通义千问 API
        response = requests.post(API_URL, json=data, headers=headers)
        response.raise_for_status()
        
        # 解析响应
        result = response.json()
        if "output" in result and "text" in result["output"]:
            story = result["output"]["text"].strip()
            return jsonify({"story": story})
        else:
            return jsonify({"error": "无法生成故事，请稍后重试"}), 500

    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"请求失败: {str(e)}"}), 500
    except Exception as e:
        return jsonify({"error": f"服务器内部错误: {str(e)}"}), 500

@app.route('/')
def index():
    return send_from_directory(app.config['UPLOAD_FOLDER'], 'index.html')

if __name__ == '__main__':
    import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
