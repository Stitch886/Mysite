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

// 2. 预设歌曲列表（可按需添加个人音乐资源）
export const songs: PresetSong[] = [];
