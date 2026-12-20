// 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import { lazy } from 'react';
import { Route } from '../../router';

// True fill: a bot's trades priced again on the recorded order book.
const routes: Route[] = [
  { path: 'bot/:file/fill', screen: lazy(() => import('./Fill')), nav: 'Bots', title: 'True fill' },
];
export default routes;
