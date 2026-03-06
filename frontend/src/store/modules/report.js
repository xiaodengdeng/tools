export default {
  namespaced: true,
  state: {
    currentReport: null,
    historyList: uni.getStorageSync('reportHistory') || []
  },
  mutations: {
    SET_CURRENT_REPORT(state, report) {
      state.currentReport = report
    },
    ADD_HISTORY(state, report) {
      const history = {
        ...report,
        id: Date.now(),
        uploadTime: new Date().toISOString()
      }
      state.historyList.unshift(history)
      uni.setStorageSync('reportHistory', state.historyList)
    },
    DELETE_HISTORY(state, id) {
      state.historyList = state.historyList.filter(item => item.id !== id)
      uni.setStorageSync('reportHistory', state.historyList)
    },
    CLEAR_HISTORY(state) {
      state.historyList = []
      uni.removeStorageSync('reportHistory')
    }
  }
}
