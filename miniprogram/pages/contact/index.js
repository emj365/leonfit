Page({
  onShareAppMessage() { return { title: '联系 Leon Fitness 上海私人健身', path: '/pages/contact/index' }; },
  onShareTimeline() { return { title: '联系 Leon Fitness 上海私人健身' }; },
  data: { contact: {} },
  onShow() { getApp().getContent((data) => this.setData({ contact: data.contact })); },
  call() { wx.makePhoneCall({ phoneNumber: this.data.contact.phone }); },
  copy(e) { wx.setClipboardData({ data: this.data.contact[e.currentTarget.dataset.field] }); }
});
