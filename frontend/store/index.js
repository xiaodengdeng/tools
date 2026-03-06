import { createStore } from 'vuex'
import user from './modules/user'
import report from './modules/report'

export default createStore({
  modules: {
    user,
    report
  }
})
