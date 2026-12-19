Page({
  onShareAppMessage() { return { title: '探索 Leon Fitness 私教与训练课程', path: '/pages/services/index' }; },
  onShareTimeline() { return { title: '探索 Leon Fitness 私教与训练课程' }; },
  data: { groups: [
    { label: 'PERSONAL TRAINING', ids: ['personal-training', 'in-home-training', 'weight-training', 'wedding-shape-up', 'kids-fitness'] },
    { label: 'MARTIAL ARTS', ids: ['kickboxing', 'brazilian-jiu-jitsu', 'tai-chi', 'kungfu'] },
    { label: 'MORE TO EXPLORE', ids: ['trainer', 'rate', 'product', 'location'] }
  ], groupsWithTitles: [] },
  onShow() { getApp().getContent((data) => this.setData({ groupsWithTitles: this.data.groups.map((group) => ({ label: group.label, pages: group.ids.filter((id) => data.pages[id]).map((id) => ({ id, title: data.pages[id].title })) })) })); },
  detail(e) { wx.navigateTo({ url: '/pages/detail/index?id=' + e.currentTarget.dataset.id }); }
});
