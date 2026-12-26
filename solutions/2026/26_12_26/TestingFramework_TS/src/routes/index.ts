import { Router } from "express";
import accountRoutes from "./accountRoutes";
import authRoutes from "./authRoutes";
import cartRoutes from "./cartRoutes";
import catalogRoutes from "./catalogRoutes";
import checkoutRoutes from "./checkoutRoutes";
import orderRoutes from "./orderRoutes";

const router = Router();

router.use(authRoutes);
router.use(accountRoutes);
router.use(catalogRoutes);
router.use(cartRoutes);
router.use(checkoutRoutes);
router.use(orderRoutes);

export default router;
