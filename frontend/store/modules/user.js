export default {
  namespaced: true,
  state: {
    token: uni.getStorageSync('token') || '',
    openid: uni.getStorageSync('openid') || '',
    nickname: uni.getStorageSync('nickname') || '',
    avatar: uni.getStorageSync('avatar') || ''
  },
  mutations: {
    SET_USER_INFO(state, payload) {
      state.token = payload.token
      state.openid = payload.openid
      state.nickname = payload.nickname || ''
      state.avatar = payload.avatar || ''
      
      uni.setStorageSync('token', payload.token)
      uni.setStorageSync('openid', payload.openid)
      uni.setStorageSync('nickname', payload.nickname || '')
      uni.setStorageSync('avatar', payload.avatar || '')
    },
    CLEAR_USER_INFO(state) {
      state.token = ''
      state.openid = ''
      state.nickname = ''
      state.avatar = ''
      
      uni.removeStorageSync('token')
      uni.removeStorageSync('openid')
      uni.removeStorageSync('nickname')
      uni.removeStorageSync('avatar')
    }
  },
  actions: {
    login({ commit }, userInfo) {
      commit('SET_USER_INFO', userInfo)
    },
    logout({ commit }) {
      commit('CLEAR_USER_INFO')
    }
  }
}
