import { Router } from "express";
import { home, login, loginPage, logout } from "../controllers/authController";

const router = Router();

router.get("/", home);
router.get("/login", loginPage);
router.post("/login", login);
router.post("/logout", logout);

export default router;
