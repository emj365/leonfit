Page({
  onShareAppMessage() { return { title: 'Leon Fitness 训练相册', path: '/pages/gallery/index' }; },
  onShareTimeline() { return { title: 'Leon Fitness 训练相册' }; },
  data: { images: [], visible: [], count: 24 },
  onShow() { getApp().getContent((data) => { const images = data.pages.gallery.images; this.setData({ images, visible: images.slice(0, this.data.count) }); }); },
  more() { const count = this.data.count + 24; this.setData({ count, visible: this.data.images.slice(0, count) }); },
  preview(e) { wx.previewImage({ current: e.currentTarget.dataset.url, urls: this.data.images }); },
  videos() { wx.navigateTo({ url: '/pages/videos/index' }); }
});
