// 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import { lazy } from 'react';
import { Route } from '../../router';

// What's new: reached from Settings (About), from search, from the bell when a newer version is out, and opened
// by itself the first time an updated app starts.
const routes: Route[] = [
  { path: 'update', screen: lazy(() => import('./Update')), title: "What's new" },
];
export default routes;
