Page({
  onShareAppMessage() {
    const id = encodeURIComponent(this.id || 'index');
    const title = this.data.page ? this.data.page.title + ' | Leon Fitness' : 'Leon Fitness | 上海私人健身';
    return { title, path: '/pages/detail/index?id=' + id };
  },
  onShareTimeline() {
    const id = encodeURIComponent(this.id || 'index');
    const title = this.data.page ? this.data.page.title + ' | Leon Fitness' : 'Leon Fitness | 上海私人健身';
    return { title, query: 'id=' + id };
  },
  data: { page: null },
  onLoad(options) { this.id = options.id || 'index'; },
  onShow() { getApp().getContent((data) => { const page = data.pages[this.id]; if (page) { this.setData({ page }); wx.setNavigationBarTitle({ title: page.title }); } }); },
  preview(e) { wx.previewImage({ current: e.currentTarget.dataset.url, urls: this.data.page.images }); },
  contact() { wx.switchTab({ url: '/pages/contact/index' }); }
});
