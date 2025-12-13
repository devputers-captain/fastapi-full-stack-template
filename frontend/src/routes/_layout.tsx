import { Navbar } from "@/components/Common/Navbar"
import { Sidebar } from "@/components/Common/Sidebar"
import { Box, Container, Flex } from "@chakra-ui/react"
import { Outlet, createFileRoute, redirect } from "@tanstack/react-router"

export const Route = createFileRoute("/_layout")({
  beforeLoad: ({ context }) => {
    // Check if user is authenticated
    const token = localStorage.getItem("token")
    if (!token) {
      throw redirect({
        to: "/login",
      })
    }
  },
  component: LayoutComponent,
})

function LayoutComponent() {
  return (
    <Flex h="100vh">
      <Sidebar />
      <Box flex="1" overflow="auto">
        <Navbar />
        <Container maxW="7xl" py={8}>
          <Outlet />
        </Container>
      </Box>
    </Flex>
  )
}
