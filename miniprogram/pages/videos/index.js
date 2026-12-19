Page({
  onShareAppMessage() { return { title: 'Leon Fitness 训练视频', path: '/pages/videos/index' }; },
  onShareTimeline() { return { title: 'Leon Fitness 训练视频' }; },
  data: { videos: [], selected: null },
  onShow() { getApp().getContent((data) => this.setData({ videos: data.videos })); },
  select(e) { this.setData({ selected: this.data.videos[e.currentTarget.dataset.index] }); wx.pageScrollTo({ scrollTop: 0, duration: 250 }); }
});
