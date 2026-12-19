Page({
  onShareAppMessage() { return { title: 'Leon Fitness | 上海私人健身', path: '/pages/home/index' }; },
  onShareTimeline() { return { title: 'Leon Fitness | 上海私人健身' }; },
  data: { intro: '' },
  onShow() { getApp().getContent((data) => { const first = data.pages.index.blocks.find((item) => item.type === 'text'); this.setData({ intro: first ? first.text : '' }); }); },
  detail(e) { wx.navigateTo({ url: '/pages/detail/index?id=' + e.currentTarget.dataset.id }); },
  training() { wx.switchTab({ url: '/pages/services/index' }); },
  videos() { wx.navigateTo({ url: '/pages/videos/index' }); },
  contact() { wx.switchTab({ url: '/pages/contact/index' }); }
});
