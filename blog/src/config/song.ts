// 1. 预设歌曲的数据类型接口
export interface PresetSong {
  id: string;
  name: string;
  artist: string;
  src: string;
  cover?: string;
  isPreset: boolean;
  describe?: string;
}

// 2. 预设歌曲列表（Kevin MacLeod · Creative Commons: By Attribution 4.0 License）
export const songs: PresetSong[] = [
  {
    id: 'preset_ripples',
    name: 'Ripples · 水波微澜',
    artist: 'Kevin MacLeod',
    src: '/audio/ripples.mp3',
    cover: '/natsume/album-summer.jpg',
    isPreset: true,
    describe: '日式筝曲与流水般清澈的旋律 · CC BY 4.0 (incompetech.com)',
  },
  {
    id: 'preset_ishikari_lore',
    name: 'Ishikari Lore · 石狩川谣',
    artist: 'Kevin MacLeod',
    src: '/audio/ishikari-lore.mp3',
    cover: '/natsume/cover-bamboo.jpg',
    isPreset: true,
    describe: '日本筝与竹笛轻奏，微风拂过暮色乡野 · CC BY 4.0 (incompetech.com)',
  },
  {
    id: 'preset_senbazuru',
    name: 'Senbazuru · 千羽鹤',
    artist: 'Kevin MacLeod',
    src: '/audio/senbazuru.mp3',
    cover: '/natsume/cover-yuujinchou.jpg',
    isPreset: true,
    describe: '温润的日本筝、弦乐与长笛交织的静谧和风 · CC BY 4.0 (incompetech.com)',
  },
  {
    id: 'preset_gymnopedie_1',
    name: 'Gymnopédie No. 1 · 裸足舞曲',
    artist: 'Erik Satie / Kevin MacLeod',
    src: '/audio/gymnopedie-no-1.mp3',
    cover: '/natsume/player-cover.svg',
    isPreset: true,
    describe: '萨蒂经典夜色独奏钢琴 · CC BY 4.0 (incompetech.com)',
  },
];
