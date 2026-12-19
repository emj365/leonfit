const bundled = require('./data/content.js');
App({
  content: bundled,
  pending: true,
  listeners: [],
  onLaunch() {
    wx.request({
      url: 'https://www.shanghai-personaltraining.com/miniprogram-data/content-v1.json',
      timeout: 8000,
      success: (res) => {
        const data = res.data;
        if (res.statusCode === 200 && data && data.version === 1 && data.pages && data.pages.index && data.contact && Array.isArray(data.videos)) {
          this.content = data;
        }
      },
      complete: () => {
        this.pending = false;
        this.listeners.splice(0).forEach((listener) => listener(this.content));
      }
    });
  },
  getContent(callback) {
    callback(this.content);
    if (this.pending) this.listeners.push(callback);
  }
});
