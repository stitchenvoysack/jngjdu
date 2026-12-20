// 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import { lazy } from 'react';
import { Route } from '../../router';

// The routes of this area. The screen is loaded when it is first opened.
const routes: Route[] = [
  { path: 'docs', screen: lazy(() => import('./Docs')), nav: 'Docs', title: 'Docs' },
];
export default routes;
