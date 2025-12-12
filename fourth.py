import streamlit as st

# 页面基础配置：标题+自定义图标
st.set_page_config(page_title='音乐', page_icon='φ(*￣0￣)')
st.title("简易音乐播放器")

# 初始化会话状态：保存当前播放歌曲的索引（首次打开默认第1首）
if 'ind' not in st.session_state:
    st.session_state['ind'] = 0

# 音乐+封面数组：每个条目包含封面URL、歌曲名、音频URL（一一对应）
music_list = [  # 重命名为music_list更贴合功能，原images命名不够准确
    {
        'cover_url':"http://p2.music.126.net/gse6x81HSUvPR83H1ACI_A==/5990139348552924.jpg?param=130y130",
        'song_name':'1965',
        'audio_url':'https://music.163.com/song/media/outer/url?id=5257138.mp3' 
    },
    {
        'cover_url':"http://p2.music.126.net/XMvz3wqB6ZD3EEB6Ua4N7Q==/109951171491843479.jpg?param=130y130",
        'song_name':'我是愤怒',
        'audio_url':'https://music.163.com/song/media/outer/url?id=188918.mp3'  
    },
    {
        'cover_url':"http://p1.music.126.net/gzY480I8iog5p0RnuYjV2Q==/109951165611278716.jpg?param=130y130",
        'song_name':'天涯',
        'audio_url':'https://music.163.com/song/media/outer/url?id=1425488080.mp3' 
    }
]  

# 显示当前索引对应的歌曲封面
st.image(
    music_list[st.session_state['ind']]['cover_url'],  # 当前索引的封面
    caption=music_list[st.session_state['ind']]['song_name'],  # 当前索引的歌曲名
    use_column_width=True
) 

# 下一首函数：索引+1，超出总数则回到第1首（循环）
def next_song():
    st.session_state['ind'] = (st.session_state['ind'] + 1) % len(music_list)

# 上一首函数：索引-1，小于0则回到最后1首（循环）
def prev_song():
    st.session_state['ind'] = (st.session_state['ind'] - 1) % len(music_list)

# 创建两列布局，放置切歌按钮
c1, c2 = st.columns(2)

with c1:
    st.button("上一首", on_click=prev_song, use_container_width=True)

with c2:
    st.button("下一首", on_click=next_song, use_container_width=True)

# 播放当前索引对应的音频（核心：同步索引）
st.audio(
    music_list[st.session_state['ind']]['audio_url'],  # 读取当前索引的音频URL
    format='audio/mp3',  # 指定音频格式，提升兼容性
    autoplay=False  # 关闭自动播放（浏览器通常限制自动播放音频）
)

# 功能说明区域
st.header('音乐播放器功能说明')
st.text('1.播放/暂停：点击音频组件中间的按钮控制音乐播放')
st.text('2.切歌功能：点击「上一首/下一首」按钮，同步切换封面和歌曲')
st.text('3.歌曲列表：当前支持3首歌曲循环切换')

# 示例代码展示
python_code = '''享受音乐
'''
st.code(python_code, language='python')